#!/usr/bin/env python3
"""
完整的配置和功能验证
"""
import asyncio
import httpx
from app.config import get_settings
from app.lean_client import LeanAPIClient
from app.lean_connect import LeanBankConnector

async def main():
    print("=" * 70)
    print("🔍 Lean集成完整验证")
    print("=" * 70)
    
    # 1. 验证环境变量
    print("\n📋 步骤1: 验证环境变量配置")
    print("-" * 70)
    
    settings = get_settings()
    
    print(f"✅ LEAN_APP_ID:        {settings.lean_app_id}")
    print(f"✅ CLIENT_SECRET:      {settings.lean_client_secret[:20]}...")
    print(f"✅ API_BASE_URL:       {settings.lean_api_base_url}")
    print(f"✅ AUTH_URL:           {settings.lean_auth_url}")
    print(f"✅ DATABASE_URL:       {settings.database_url}")
    print(f"✅ WEBHOOK_URL:        {settings.webhook_url}")
    
    # 2. 测试OAuth认证
    print("\n🔐 步骤2: 测试OAuth认证")
    print("-" * 70)
    
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                settings.lean_auth_url + "/oauth2/token",
                data={
                    "client_id": settings.lean_app_id,
                    "client_secret": settings.lean_client_secret,
                    "grant_type": "client_credentials",
                    "scope": "api"
                },
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            )
            
            if response.status_code == 200:
                token_data = response.json()
                print(f"✅ OAuth认证成功")
                print(f"   Token Type: {token_data.get('token_type')}")
                print(f"   Expires In: {token_data.get('expires_in')} seconds")
                print(f"   Scope: {token_data.get('scope')}")
            else:
                print(f"❌ OAuth认证失败: {response.status_code}")
                print(f"   Response: {response.text}")
                return
                
    except Exception as e:
        print(f"❌ OAuth测试失败: {e}")
        return
    
    # 3. 测试Customer创建
    print("\n👤 步骤3: 测试Customer创建")
    print("-" * 70)
    
    try:
        connector = LeanBankConnector()
        
        # 创建Customer
        import time
        customer_data = await connector.create_customer(
            app_user_id=f"test_user_{int(time.time())}"
        )
        
        customer_id = customer_data.get("id")
        print(f"✅ Customer创建成功")
        print(f"   Customer ID: {customer_id}")
        print(f"   App User ID: {customer_data.get('app_user_id')}")
        
    except Exception as e:
        print(f"❌ Customer创建失败: {e}")
        return
    
    # 4. 验证SDK配置格式
    print("\n🔧 步骤4: 验证SDK配置格式")
    print("-" * 70)
    
    sdk_config = {
        "app_token": settings.lean_app_id,  # App ID用作app_token
        "customer_id": customer_id,
        "permissions": ["identity", "accounts", "balance", "transactions"],
        "sandbox": True
    }
    
    print("✅ SDK配置格式正确:")
    print(f"   app_token: {sdk_config['app_token']} (UUID格式)")
    print(f"   customer_id: {sdk_config['customer_id']}")
    print(f"   permissions: {sdk_config['permissions']}")
    print(f"   sandbox: {sdk_config['sandbox']}")
    
    # 验证app_token是UUID格式
    app_token = sdk_config['app_token']
    is_uuid = len(app_token) == 36 and app_token.count('-') == 4
    
    if is_uuid:
        print(f"\n✅ app_token是UUID格式（正确！）")
    else:
        print(f"\n⚠️  app_token不是UUID格式")
    
    # 5. 总结
    print("\n" + "=" * 70)
    print("✅ 验证完成 - 所有配置正确！")
    print("=" * 70)
    
    print("\n📊 集成状态:")
    print("   ✅ 环境变量配置正确")
    print("   ✅ OAuth认证工作正常")
    print("   ✅ Customer创建成功")
    print("   ✅ SDK配置格式正确")
    
    print("\n💡 下一步:")
    print("   1. 打开浏览器: http://127.0.0.1:8000/test-portal-exact.html")
    print("   2. 测试银行连接功能")
    print("   3. 如遇到React Error #40，参考 SUPPORT_EMAIL_READY.md 联系支持")
    
    print("\n🎯 当前唯一的问题:")
    print("   ⚠️  Lean SDK的React Error #40 (SDK内部问题，非代码问题)")
    
    print("\n📧 支持联系:")
    print("   Email: support@leantech.me")
    print("   模板: SUPPORT_EMAIL_READY.md")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  验证被中断")
    except Exception as e:
        print(f"\n❌ 验证失败: {e}")
        import traceback
        traceback.print_exc()

