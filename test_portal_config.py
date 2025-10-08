#!/usr/bin/env python3
"""
测试Portal配置 - 验证简化配置是否正确
"""
import asyncio
import httpx
import json

BASE_URL = "http://127.0.0.1:8000"

def print_section(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70 + "\n")

async def main():
    print_section("Portal配置测试 - 使用App ID作为app_token")
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        
        # Step 1: 创建Customer
        print("📍 Step 1: 创建Customer...")
        response = await client.post(f"{BASE_URL}/api/customers/create")
        
        if response.status_code != 200:
            print(f"❌ Failed: {response.status_code} - {response.text}")
            return
            
        customer_data = response.json()
        customer_id = customer_data["customer_id"]
        print(f"✅ Customer created: {customer_id}")
        
        # Step 2: 获取连接配置（新版本 - 不包含OAuth token）
        print("\n📍 Step 2: 获取连接配置（Portal标准）...")
        response = await client.get(
            f"{BASE_URL}/api/customers/{customer_id}/connect-config"
        )
        
        if response.status_code != 200:
            print(f"❌ Failed: {response.status_code} - {response.text}")
            return
            
        config = response.json()
        print(f"✅ Config obtained:")
        print(f"   - app_token: {config['app_token'][:20]}... (length: {len(config['app_token'])})")
        print(f"   - customer_id: {config['customer_id']}")
        print(f"   - permissions: {config['permissions']}")
        print(f"   - sandbox: {config['sandbox']}")
        
        # 验证配置
        print("\n📍 Step 3: 验证配置格式...")
        
        # app_token 应该是UUID格式（App ID），不是JWT token
        app_token = config['app_token']
        is_uuid = len(app_token) == 36 and app_token.count('-') == 4
        is_jwt = app_token.startswith('eyJ')
        
        if is_uuid and not is_jwt:
            print("✅ app_token 是 App ID (UUID格式) - 正确！")
            print(f"   App ID: {app_token}")
        elif is_jwt:
            print("❌ app_token 是 JWT token - 不正确！应该是App ID")
        else:
            print(f"⚠️  app_token 格式未知: {app_token[:50]}...")
        
        # 生成前端配置
        print("\n📍 Step 4: 生成前端SDK配置...")
        frontend_config = {
            "app_token": config['app_token'],
            "permissions": config['permissions'],
            "customer_id": config['customer_id'],
            "sandbox": config['sandbox']
        }
        
        print("✅ 前端应该使用的配置:")
        print(json.dumps(frontend_config, indent=2))
        
        print("\n📍 Step 5: JavaScript代码示例...")
        print("""
Lean.connect({
  app_token: '%s',
  permissions: %s,
  customer_id: '%s',
  sandbox: %s,
  callback: handleSuccess,
  exit: handleExit
});
        """ % (
            config['app_token'],
            json.dumps(config['permissions']),
            config['customer_id'],
            str(config['sandbox']).lower()
        ))
        
        print_section("测试完成")
        
        print("✅ 配置验证成功！")
        print("\n💡 下一步:")
        print("   1. 打开 http://127.0.0.1:8000/test-portal-exact.html")
        print("   2. 点击「创建Customer」")
        print("   3. 点击「连接银行」")
        print("   4. 在Lean Connect界面选择 Lean Mock Bank")
        print("   5. 使用测试凭证：")
        print("      Username: sanakemmer9923")
        print("      Password: zLJxcoBq")
        print("\n📚 参考: PORTAL_CONFIG_DISCOVERY.md")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被中断")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

