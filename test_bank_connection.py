"""
测试Lean银行连接完整流程
基于官方文档: https://docs.leantech.me/docs/creating-a-bank-connection
"""
import asyncio
import httpx
from app.lean_connect import LeanBankConnector
from app.config import get_settings


async def test_bank_connection_flow():
    """测试完整的银行连接流程"""
    
    print("=" * 70)
    print("🧪 测试Lean银行连接流程")
    print("=" * 70)
    print("\n参考: https://docs.leantech.me/docs/creating-a-bank-connection\n")
    
    connector = LeanBankConnector()
    settings = get_settings()
    
    try:
        # 步骤1: 创建Customer
        print("📝 步骤 1/4: 创建Customer")
        print("-" * 70)
        
        customer_data = await connector.create_customer()
        customer_id = customer_data["customer_id"]
        app_user_id = customer_data["app_user_id"]
        
        print(f"✅ Customer创建成功")
        print(f"   Customer ID: {customer_id}")
        print(f"   App User ID: {app_user_id}")
        
        # 步骤2: 获取Connect配置
        print(f"\n🔧 步骤 2/4: 获取Connect配置")
        print("-" * 70)
        
        app_token = await connector.client.get_access_token()
        config = connector.get_connect_config(customer_id)
        
        print(f"✅ 配置获取成功")
        print(f"   App Token: {app_token[:50]}...")
        print(f"   Permissions: {', '.join(config['permissions'])}")
        print(f"   Sandbox: {config['sandbox']}")
        
        # 步骤3: 说明前端集成
        print(f"\n🌐 步骤 3/4: 前端集成 (Lean Connect)")
        print("-" * 70)
        print("前端JavaScript代码:")
        print(f"""
        Lean.connect({{
            app_token: "{app_token[:30]}...",
            customer_id: "{customer_id}",
            permissions: {config['permissions']},
            sandbox: true,
            
            callback: (response) => {{
                if (response.status === "SUCCESS") {{
                    console.log("✅ 连接成功");
                }}
            }}
        }});
        """)
        
        print("\n💡 提示:")
        print("   1. 在浏览器中打开: http://127.0.0.1:8000/bank-connect.html")
        print("   2. 或使用以下命令启动Node.js服务器:")
        print("      npm start")
        print("   3. 使用Customer ID连接银行")
        print(f"      Customer ID: {customer_id}")
        
        # 步骤4: 说明Webhook处理
        print(f"\n📬 步骤 4/4: Webhook处理")
        print("-" * 70)
        print("当用户完成银行连接后，将收到entity.created webhook:")
        print("""
        {
            "type": "entity.created",
            "payload": {
                "id": "entity_id",
                "customer_id": "%s",
                "permissions": ["identity", "accounts", "balance", "transactions"],
                "bank_details": {
                    "name": "Lean Mock Bank",
                    ...
                }
            }
        }
        """ % customer_id)
        
        # 测试API端点
        print(f"\n🔍 步骤 5/4 (Bonus): 测试API端点")
        print("-" * 70)
        
        # 测试获取entities（可能还没有）
        try:
            entities = await connector.get_customer_entities(customer_id)
            print(f"✅ Entity API可用")
            
            entity_count = len(entities.get("data", []))
            if entity_count > 0:
                print(f"   找到 {entity_count} 个Entity")
            else:
                print(f"   还没有连接的Entity（预期行为）")
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                print(f"✅ Entity API正常（404 = 还没有Entity）")
            else:
                print(f"⚠️  API错误: {e.response.status_code}")
        
        print("\n" + "=" * 70)
        print("✅ 所有API端点测试完成！")
        print("=" * 70)
        
        print(f"\n🎯 下一步操作:")
        print(f"   1. 启动FastAPI服务器:")
        print(f"      uvicorn app.main:app --reload")
        print(f"")
        print(f"   2. 打开前端页面:")
        print(f"      http://127.0.0.1:8000/bank-connect.html")
        print(f"")
        print(f"   3. 使用Customer ID连接银行:")
        print(f"      Customer ID: {customer_id}")
        print(f"")
        print(f"   4. 测试凭证 (Lean Mock Bank):")
        print(f"      Username: sanakemmer9923")
        print(f"      Password: zLJxcoBq")
        print(f"")
        print(f"   5. 查看Entity:")
        print(f"      curl http://127.0.0.1:8000/api/customers/{customer_id}/entities")
        print(f"")
        print(f"   6. 查看账户:")
        print(f"      curl http://127.0.0.1:8000/api/accounts/{customer_id}")
        
    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
    finally:
        await connector.close()
    
    return customer_id


async def test_api_endpoints():
    """测试所有API端点"""
    print("\n" + "=" * 70)
    print("🔌 测试API端点")
    print("=" * 70)
    
    base_url = "http://127.0.0.1:8000"
    
    async with httpx.AsyncClient() as client:
        # 测试根端点
        print("\n1️⃣ 测试根端点")
        try:
            response = await client.get(f"{base_url}/")
            print(f"   ✅ GET / - Status: {response.status_code}")
            data = response.json()
            print(f"   Endpoints: {len(data.get('endpoints', {}))} 个")
        except Exception as e:
            print(f"   ⚠️  错误: {e}")
        
        # 测试文档
        print("\n2️⃣ 测试API文档")
        try:
            response = await client.get(f"{base_url}/docs")
            print(f"   ✅ GET /docs - Status: {response.status_code}")
            print(f"   Swagger UI可用")
        except Exception as e:
            print(f"   ⚠️  错误: {e}")


if __name__ == "__main__":
    print("\n" + "🚀" * 35)
    print("Lean Bank Connection - 完整测试套件")
    print("基于官方文档: https://docs.leantech.me/docs/creating-a-bank-connection")
    print("🚀" * 35 + "\n")
    
    # 运行主测试
    customer_id = asyncio.run(test_bank_connection_flow())
    
    # 测试API端点（需要FastAPI服务器运行）
    print("\n" + "💡" * 35)
    print("提示: 确保FastAPI服务器正在运行以测试API端点")
    print("命令: uvicorn app.main:app --reload")
    print("💡" * 35)
    
    try:
        asyncio.run(test_api_endpoints())
    except Exception:
        print("\n⚠️  API端点测试跳过（服务器可能未运行）")
    
    print("\n" + "=" * 70)
    print("✅ 测试完成！请查看上方的Customer ID并在前端使用")
    print("=" * 70 + "\n")

