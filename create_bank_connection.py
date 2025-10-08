#!/usr/bin/env python3
"""
根据Lean文档创建Bank Connection
参考: https://docs.leantech.me/docs/creating-a-bank-connection
"""

import asyncio
import httpx
import json
from app.config import get_settings

async def create_bank_connection():
    """创建银行连接的完整流程"""
    settings = get_settings()
    customer_id = "46340375-ec7b-46c3-a5b3-e7be51804358"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        print("=" * 70)
        print("🏦 创建Bank Connection - 完整流程")
        print("=" * 70)
        
        # Step 1: 获取access token
        print("\n步骤 1/3: 获取Access Token")
        print("-" * 70)
        
        auth_url = f"{settings.lean_auth_url}/oauth2/token"
        token_payload = {
            "client_id": settings.lean_app_id,
            "client_secret": settings.lean_client_secret,
            "grant_type": "client_credentials",
            "scope": "api"
        }
        token_response = await client.post(
            auth_url,
            data=token_payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        
        if token_response.status_code != 200:
            print(f"❌ 获取token失败: {token_response.text}")
            return
        
        access_token = token_response.json()["access_token"]
        print(f"✅ Token获取成功")
        
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        # Step 2: 创建Entity (Payment Source/Intent)
        print("\n步骤 2/3: 创建Entity (触发bank connection)")
        print("-" * 70)
        print("尝试方法1: 创建Payment Source...")
        
        # 方法1: 创建payment source
        source_url = f"{settings.lean_api_base_url}/payments/v1/sources"
        source_data = {
            "customer_id": customer_id,
            "destination_id": None,  # 用于创建连接
            "bank_identifier": "LEAN_MB1_SAU"  # Lean Mock Bank - Saudi
        }
        
        response1 = await client.post(
            source_url,
            json=source_data,
            headers=headers
        )
        
        print(f"响应状态: {response1.status_code}")
        print(f"响应内容: {response1.text[:500]}")
        
        # 方法2: 创建Connect Link
        if response1.status_code not in [200, 201]:
            print("\n尝试方法2: 创建Lean Connect Link...")
            
            connect_url = f"{settings.lean_api_base_url}/connect/v1/link"
            connect_data = {
                "customer_id": customer_id,
                "permissions": ["accounts", "identity", "transactions", "balance"],
                "bank_identifier": "LEAN_MB1_SAU",
                "redirect_url": "https://example.com/callback"
            }
            
            response2 = await client.post(
                connect_url,
                json=connect_data,
                headers=headers
            )
            
            print(f"响应状态: {response2.status_code}")
            print(f"响应内容: {response2.text[:500]}")
            
            if response2.status_code in [200, 201]:
                result = response2.json()
                link_url = result.get("link_url") or result.get("url")
                
                if link_url:
                    print(f"\n✅ Connect Link创建成功!")
                    print(f"🔗 打开此链接连接银行:")
                    print(f"   {link_url}")
                    print(f"\n   使用测试凭证:")
                    print(f"   Username: sanakemmer9923")
                    print(f"   Password: zLJxcoBq")
                    return
        
        # 方法3: 直接创建Entity
        if response1.status_code not in [200, 201]:
            print("\n尝试方法3: 创建Entity...")
            
            entity_url = f"{settings.lean_api_base_url}/entities/v1"
            entity_data = {
                "customer_id": customer_id,
                "type": "PAYMENT_SOURCE",
                "bank_identifier": "LEAN_MB1_SAU"
            }
            
            response3 = await client.post(
                entity_url,
                json=entity_data,
                headers=headers
            )
            
            print(f"响应状态: {response3.status_code}")
            print(f"响应内容: {response3.text[:500]}")
        
        # Step 3: 给出手动操作指引
        print("\n" + "=" * 70)
        print("📋 如果API方式失败,请使用Developer Portal手动操作:")
        print("=" * 70)
        
        print(f"""
1. 访问: https://dev.leantech.me
2. 登录账户
3. 导航到: Bank connections 或 Integration 页面
4. 查找: "Test users" 或 "Add connection" 按钮
5. 操作步骤:
   
   a) 选择Customer:
      - Customer ID: {customer_id}
      - App User ID: test0
   
   b) 选择银行:
      - Bank: Lean Mock Bank
      - Identifier: LEAN_MB1_SAU (Saudi Arabia)
   
   c) 使用测试凭证:
      - Username: sanakemmer9923
      - Password: zLJxcoBq
   
   d) 完成授权流程
   
   e) 等待连接成功提示

6. 验证连接:
   curl "http://127.0.0.1:8000/api/accounts/{customer_id}"
   
   成功会返回账户列表,而不是404错误
        """)
        
        print("=" * 70)
        print("💡 提示: Portal UI方式是最可靠的测试方法")
        print("=" * 70)

if __name__ == "__main__":
    asyncio.run(create_bank_connection())
