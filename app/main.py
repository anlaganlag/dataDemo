from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime
import json
import httpx

from app.config import get_settings
from app.database import init_db, get_db_session
from app.lean_client import LeanAPIClient
from app.lean_connect import LeanBankConnector
from app.models import Transaction, WebhookEvent
from pydantic import BaseModel

app = FastAPI(title="Lean API Integration", version="1.0.0")

# 配置CORS - 允许前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
    ],
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有方法
    allow_headers=["*"],  # 允许所有headers
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()
    print("✅ Database initialized")


# Pydantic models for requests/responses
class TransactionResponse(BaseModel):
    id: int
    transaction_id: str
    customer_id: str
    account_id: str
    amount: float
    currency: str
    description: str
    transaction_date: datetime
    category: Optional[str]
    
    class Config:
        from_attributes = True


class WebhookPayload(BaseModel):
    event_type: str
    entity_id: str
    status: Optional[str] = None
    data: Optional[dict] = None


# Lean API client dependency
async def get_lean_client():
    client = LeanAPIClient()
    try:
        yield client
    finally:
        await client.close()


# Lean Bank Connector dependency
async def get_lean_connector():
    connector = LeanBankConnector()
    try:
        yield connector
    finally:
        await connector.close()


# ============ API Endpoints ============

@app.get("/")
async def root():
    return {
        "message": "Lean API Integration Service",
        "status": "running",
        "docs": "https://docs.leantech.me/docs/creating-a-bank-connection",
        "endpoints": {
            "create_customer": "/api/customers/create",
            "get_app_token": "/api/customers/{customer_id}/connect-config",
            "transactions": "/api/transactions/{customer_id}",
            "accounts": "/api/accounts/{customer_id}",
            "entities": "/api/customers/{customer_id}/entities",
            "webhook": "/api/webhooks/lean"
        }
    }


@app.post("/api/customers/create")
async def create_customer(
    app_user_id: Optional[str] = None,
    connector: LeanBankConnector = Depends(get_lean_connector)
):
    """
    创建Lean Customer
    这是银行连接流程的第一步
    """
    try:
        result = await connector.create_customer(app_user_id)
        return result
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/customers/{customer_id}/connect-config")
async def get_connect_config(
    customer_id: str,
    connector: LeanBankConnector = Depends(get_lean_connector),
    lean_client: LeanAPIClient = Depends(get_lean_client)
):
    """
    获取Lean Connect配置
    
    ✅ 最新发现：SDK需要customer-specific token！
    
    Token类型对比：
    - app_token: App ID (UUID) - 应用标识
    - access_token: Customer-specific OAuth token - 用于SDK
      * Audience: link.sandbox.leantech.me
      * Scope: customer.{customer_id}
      * 包含 connect.read, connect.write 权限
    
    这可能是解决React Error #40的关键！
    """
    try:
        # 获取customer-specific token（用于SDK）
        # 这个token的audience是link.sandbox.leantech.me，专门用于LinkSDK
        customer_token = await lean_client.get_access_token(customer_id=customer_id)
        
        # 获取连接配置
        config = connector.get_connect_config(customer_id)

        return {
            "app_token": lean_client.settings.lean_app_id,  # App ID
            "access_token": customer_token,                  # Customer-specific token for SDK
            "customer_id": customer_id,
            "permissions": config["permissions"],
            "sandbox": config["sandbox"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/customers/{customer_id}/entities")
async def get_customer_entities(
    customer_id: str,
    connector: LeanBankConnector = Depends(get_lean_connector)
):
    """
    获取Customer的所有Entity（银行连接）
    """
    try:
        entities = await connector.get_customer_entities(customer_id)
        return entities
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/entities/{entity_id}")
async def get_entity(
    entity_id: str,
    connector: LeanBankConnector = Depends(get_lean_connector)
):
    """
    获取Entity详情
    """
    try:
        entity = await connector.get_entity(entity_id)
        return entity
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/entities/{entity_id}")
async def delete_entity(
    entity_id: str,
    connector: LeanBankConnector = Depends(get_lean_connector)
):
    """
    删除Entity（断开银行连接）
    """
    try:
        result = await connector.delete_entity(entity_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/accounts/{customer_id}")
async def get_accounts(
    customer_id: str,
    lean_client: LeanAPIClient = Depends(get_lean_client)
):
    """Get customer accounts"""
    try:
        accounts = await lean_client.get_accounts(customer_id)
        return accounts
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/transactions/{customer_id}", response_model=List[TransactionResponse])
async def get_transactions(
    customer_id: str,
    account_id: Optional[str] = None,
    from_date: Optional[str] = None,
    to_date: Optional[str] = None,
    save_to_db: bool = True,
    lean_client: LeanAPIClient = Depends(get_lean_client),
    db: Session = Depends(get_db_session)
):
    """
    Get transactions for a customer
    
    Parameters:
    - customer_id: Customer ID
    - account_id: Optional account ID filter
    - from_date: Optional start date (YYYY-MM-DD)
    - to_date: Optional end date (YYYY-MM-DD)
    - save_to_db: Save transactions to database (default: True)
    """
    try:
        # Fetch transactions from Lean API
        response = await lean_client.get_transactions(
            customer_id=customer_id,
            account_id=account_id,
            from_date=from_date,
            to_date=to_date
        )
        
        transactions = []
        
        # Process and optionally save transactions
        for tx_data in response.get("data", []):
            if save_to_db:
                # Check if transaction already exists
                existing = db.query(Transaction).filter_by(
                    transaction_id=tx_data.get("id")
                ).first()
                
                if not existing:
                    transaction = Transaction(
                        transaction_id=tx_data.get("id"),
                        customer_id=customer_id,
                        account_id=tx_data.get("account_id"),
                        amount=float(tx_data.get("amount", 0)),
                        currency=tx_data.get("currency"),
                        description=tx_data.get("description", ""),
                        transaction_date=datetime.fromisoformat(
                            tx_data.get("date").replace("Z", "+00:00")
                        ),
                        category=tx_data.get("category"),
                        raw_data=json.dumps(tx_data)
                    )
                    db.add(transaction)
                    transactions.append(transaction)
                else:
                    transactions.append(existing)
            else:
                # Return raw data without saving
                transactions.append(TransactionResponse(
                    id=0,
                    transaction_id=tx_data.get("id"),
                    customer_id=customer_id,
                    account_id=tx_data.get("account_id"),
                    amount=float(tx_data.get("amount", 0)),
                    currency=tx_data.get("currency"),
                    description=tx_data.get("description", ""),
                    transaction_date=datetime.fromisoformat(
                        tx_data.get("date").replace("Z", "+00:00")
                    ),
                    category=tx_data.get("category")
                ))
        
        if save_to_db:
            db.commit()
        
        return transactions
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/balance/{customer_id}/{account_id}")
async def get_balance(
    customer_id: str,
    account_id: str,
    lean_client: LeanAPIClient = Depends(get_lean_client)
):
    """Get account balance"""
    try:
        balance = await lean_client.get_balance(customer_id, account_id)
        return balance
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/webhooks/lean")
async def receive_webhook(
    payload: dict,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db_session)
):
    """
    Receive webhook events from Lean
    根据官方文档: https://docs.leantech.me/docs/creating-a-bank-connection
    
    重要事件:
    - entity.created: 银行连接创建成功
    - payment_source.beneficiary.updated: 支付源更新
    - customer.created: 客户创建成功
    - customer.deleted: 客户删除
    """
    try:
        event_type = payload.get("type", payload.get("event_type", "unknown"))
        
        # Save webhook event
        webhook_event = WebhookEvent(
            event_type=event_type,
            entity_id=payload.get("payload", {}).get("id", ""),
            status=payload.get("payload", {}).get("status"),
            raw_payload=json.dumps(payload)
        )
        db.add(webhook_event)
        db.commit()
        
        print(f"📬 Webhook received: {event_type}")
        print(f"   Payload: {json.dumps(payload, indent=2)}")
        
        # Process webhook in background
        background_tasks.add_task(process_webhook, payload, db)
        
        return {"status": "received", "event_id": webhook_event.id}
        
    except Exception as e:
        db.rollback()
        print(f"❌ Webhook processing error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


async def process_webhook(payload: dict, db: Session):
    """
    Process webhook event in background
    根据官方文档处理不同的webhook事件
    """
    event_type = payload.get("type", payload.get("event_type"))
    webhook_payload = payload.get("payload", {})
    
    print(f"🔄 Processing webhook: {event_type}")
    
    try:
        if event_type == "entity.created":
            # 银行连接创建成功 - 这是最重要的事件
            entity_id = webhook_payload.get("id")
            customer_id = webhook_payload.get("customer_id")
            permissions = webhook_payload.get("permissions", [])
            bank_details = webhook_payload.get("bank_details", {})
            
            print(f"✅ Entity created successfully!")
            print(f"   Entity ID: {entity_id}")
            print(f"   Customer ID: {customer_id}")
            print(f"   Bank: {bank_details.get('name', 'Unknown')}")
            print(f"   Permissions: {', '.join(permissions)}")
            
            # 这里可以保存entity信息到数据库
            # 或者触发后续的数据获取流程
            
        elif event_type == "payment_source.beneficiary.updated":
            # 支付源更新
            source_id = webhook_payload.get("id")
            print(f"💳 Payment source updated: {source_id}")
            
        elif event_type == "customer.created":
            # 客户创建成功
            customer_id = webhook_payload.get("customer_id")
            print(f"👤 Customer created: {customer_id}")
            
        elif event_type == "customer.deleted":
            # 客户删除
            customer_id = webhook_payload.get("customer_id")
            print(f"🗑️  Customer deleted: {customer_id}")
            
        elif event_type == "transaction.created":
            # 交易创建 - 可以自动获取并保存
            print(f"💰 Transaction created")
            
        else:
            print(f"ℹ️  Unhandled webhook type: {event_type}")
            
    except Exception as e:
        print(f"❌ Error processing webhook: {e}")
        import traceback
        traceback.print_exc()


@app.get("/api/db/transactions")
async def get_saved_transactions(
    customer_id: Optional[str] = None,
    limit: int = 100,
    db: Session = Depends(get_db_session)
):
    """Get transactions from local database"""
    query = db.query(Transaction)

    if customer_id:
        query = query.filter(Transaction.customer_id == customer_id)

    transactions = query.order_by(
        Transaction.transaction_date.desc()
    ).limit(limit).all()

    return transactions


@app.get("/api/lean-sdk.js")
async def proxy_lean_sdk():
    """
    Proxy Lean SDK to avoid CORS issues
    Lean CDN blocks localhost origins

    Using direct SDK instead of loader to avoid version issues
    """
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            # Use direct SDK URL instead of loader
            response = await client.get(
                "https://cdn.leantech.me/link/sdk/web/latest/Lean.min.js",
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                    "Accept": "*/*"
                }
            )
            response.raise_for_status()

            from fastapi.responses import Response
            return Response(
                content=response.content,
                media_type="application/javascript",
                headers={
                    "Cache-Control": "public, max-age=3600",
                    "Access-Control-Allow-Origin": "*"
                }
            )
    except Exception as e:
        print(f"❌ Failed to proxy Lean SDK: {e}")
        raise HTTPException(status_code=502, detail=f"Failed to load Lean SDK: {str(e)}")


@app.get("/cdn-proxy/{file_path:path}")
async def proxy_cdn_resources(file_path: str):
    """
    Proxy for Lean SDK dependencies (e.g., Segment Analytics files)
    SDK dynamically loads additional resources which need to be proxied
    使用 /cdn-proxy/ 前缀以避免与 /api/ 端点冲突
    """
    try:
        # Map common CDN resources
        cdn_mappings = {
            "ajs-destination": "https://cdn.segment.com/next-integrations",
            "lean-sdk": "https://cdn.leantech.me/link/sdk/web/latest"
        }

        # Determine base URL
        base_url = None
        for key, url in cdn_mappings.items():
            if key in file_path:
                base_url = url
                break

        if not base_url:
            # Default to Lean CDN
            base_url = "https://cdn.leantech.me/link/sdk/web/latest"

        full_url = f"{base_url}/{file_path.split('/')[-1]}"

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(
                full_url,
                headers={
                    "User-Agent": "Mozilla/5.0",
                    "Accept": "*/*"
                }
            )

            if response.status_code == 404:
                raise HTTPException(status_code=404, detail=f"Resource not found: {file_path}")

            response.raise_for_status()

            from fastapi.responses import Response
            content_type = response.headers.get("content-type", "application/javascript")

            return Response(
                content=response.content,
                media_type=content_type,
                headers={
                    "Cache-Control": "public, max-age=3600",
                    "Access-Control-Allow-Origin": "*"
                }
            )
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            raise HTTPException(status_code=404, detail=f"CDN resource not found: {file_path}")
        print(f"❌ Failed to proxy CDN resource {file_path}: {e}")
        raise HTTPException(status_code=502, detail=str(e))
    except Exception as e:
        print(f"❌ Failed to proxy CDN resource {file_path}: {e}")
        raise HTTPException(status_code=502, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
