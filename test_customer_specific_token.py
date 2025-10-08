#!/usr/bin/env python3
"""
测试customer-specific token配置
"""
import asyncio
import httpx
import json
import base64

BASE_URL = "http://127.0.0.1:8000"

def decode_jwt_payload(token):
    """解码JWT token的payload部分"""
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        payload_part = parts[1]
        # 添加padding
        padding = 4 - len(payload_part) % 4
        if padding != 4:
            payload_part += '=' * padding
        
        decoded = base64.urlsafe_b64decode(payload_part)
        return json.loads(decoded)
    except Exception as e:
        print(f"   ⚠️ 无法解码token: {e}")
        return None

async def main():
    print("=" * 80)
    print("🔍 测试Customer-Specific Token配置")
    print("=" * 80)
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        
        # 步骤1: 创建Customer
        print("\n📍 步骤1: 创建Customer...")
        response = await client.post(f"{BASE_URL}/api/customers/create")
        
        if response.status_code != 200:
            print(f"❌ 失败: {response.status_code} - {response.text}")
            return
            
        customer_data = response.json()
        customer_id = customer_data["customer_id"]
        print(f"✅ Customer创建成功: {customer_id}")
        
        # 步骤2: 获取配置（应该包含customer-specific token）
        print("\n📍 步骤2: 获取Connect配置...")
        response = await client.get(
            f"{BASE_URL}/api/customers/{customer_id}/connect-config"
        )
        
        if response.status_code != 200:
            print(f"❌ 失败: {response.status_code} - {response.text}")
            return
            
        config = response.json()
        
        print(f"✅ 配置获取成功:")
        print(f"   - app_token: {config['app_token']}")
        print(f"   - access_token: {config.get('access_token', 'N/A')[:50]}...")
        print(f"   - customer_id: {config['customer_id']}")
        print(f"   - permissions: {config['permissions']}")
        print(f"   - sandbox: {config['sandbox']}")
        
        # 步骤3: 验证app_token
        print("\n📍 步骤3: 验证app_token格式...")
        app_token = config['app_token']
        is_uuid = len(app_token) == 36 and app_token.count('-') == 4
        
        if is_uuid:
            print(f"✅ app_token 是 UUID 格式 (App ID)")
        else:
            print(f"❌ app_token 不是 UUID 格式")
        
        # 步骤4: 验证access_token
        print("\n📍 步骤4: 验证access_token...")
        
        if 'access_token' not in config:
            print(f"❌ 缺少 access_token!")
            return
        
        access_token = config['access_token']
        is_jwt = access_token.startswith('eyJ')
        
        if is_jwt:
            print(f"✅ access_token 是 JWT 格式")
            
            # 解码JWT
            payload = decode_jwt_payload(access_token)
            
            if payload:
                print(f"\n   📋 Token内容:")
                print(f"      Audience: {payload.get('aud')}")
                
                # 验证audience
                expected_audience = "https://link.sandbox.leantech.me"
                actual_audience = payload.get('aud')
                
                if actual_audience == expected_audience:
                    print(f"      ✅ Audience正确 (LinkSDK专用)")
                else:
                    print(f"      ⚠️  Audience不匹配:")
                    print(f"         Expected: {expected_audience}")
                    print(f"         Actual:   {actual_audience}")
                
                # 验证customers字段
                customers = payload.get('customers', [])
                if customers:
                    print(f"      ✅ Customers: {[c.get('id') for c in customers]}")
                    
                    # 验证customer ID匹配
                    customer_ids = [c.get('id') for c in customers]
                    if customer_id in customer_ids:
                        print(f"      ✅ Customer ID匹配!")
                    else:
                        print(f"      ⚠️  Customer ID不匹配")
                else:
                    print(f"      ❌ 缺少customers字段")
                
                # 显示scopes
                scopes = payload.get('scope', [])
                print(f"      Scopes: {len(scopes)} 个")
                
                # 检查关键scopes
                required_scopes = ['connect.read', 'connect.write']
                for scope in required_scopes:
                    if scope in scopes:
                        print(f"         ✅ {scope}")
                    else:
                        print(f"         ❌ {scope} (缺失)")
        else:
            print(f"❌ access_token 不是 JWT 格式")
        
        # 步骤5: 生成前端配置
        print("\n📍 步骤5: 生成前端SDK配置...")
        
        sdk_config = {
            "app_token": config['app_token'],
            "access_token": config.get('access_token', ''),
            "customer_id": config['customer_id'],
            "permissions": config['permissions'],
            "sandbox": config['sandbox']
        }
        
        print(f"✅ SDK配置:")
        print(json.dumps(sdk_config, indent=2))
        
        # 总结
        print("\n" + "=" * 80)
        print("✅ 测试完成")
        print("=" * 80)
        
        has_app_token = is_uuid
        has_access_token = 'access_token' in config and is_jwt
        
        if payload:
            has_correct_audience = payload.get('aud') == "https://link.sandbox.leantech.me"
            has_customers = len(payload.get('customers', [])) > 0
            has_connect_scopes = 'connect.read' in scopes and 'connect.write' in scopes
        else:
            has_correct_audience = False
            has_customers = False
            has_connect_scopes = False
        
        print("\n📊 验证结果:")
        print(f"   {'✅' if has_app_token else '❌'} App Token (UUID)")
        print(f"   {'✅' if has_access_token else '❌'} Access Token (JWT)")
        print(f"   {'✅' if has_correct_audience else '❌'} Audience正确 (link.sandbox.leantech.me)")
        print(f"   {'✅' if has_customers else '❌'} 包含Customer ID")
        print(f"   {'✅' if has_connect_scopes else '❌'} 包含connect.read/write scopes")
        
        if all([has_app_token, has_access_token, has_correct_audience, has_customers, has_connect_scopes]):
            print("\n🎉 配置完美！这应该能解决React Error #40！")
            print("\n💡 下一步:")
            print("   1. 打开: http://127.0.0.1:8000/test-portal-exact.html")
            print("   2. 点击「创建Customer」")
            print("   3. 点击「连接银行」")
            print("   4. 查看是否还出现React Error #40")
        else:
            print("\n⚠️  配置有问题，需要调试")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

