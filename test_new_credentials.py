#!/usr/bin/env python3
"""
测试新的OAuth凭证
"""
import httpx
import json

# 新的凭证
CLIENT_ID = "87f2555b-4e25-4afd-9400-2f8398698af7"
CLIENT_SECRET = "38323665303733332d373138622d3437"

def test_oauth(scope: str):
    """测试OAuth token获取"""
    print(f"\n📍 测试 scope: '{scope}'")
    print("-" * 60)
    
    auth_url = "https://auth.sandbox.leantech.me/oauth2/token"
    
    payload = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "client_credentials",
        "scope": scope
    }
    
    try:
        response = httpx.post(
            auth_url,
            data=payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            timeout=30.0
        )
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 成功获取Token!")
            print(f"   Access Token: {data['access_token'][:50]}...")
            print(f"   Token Type: {data.get('token_type', 'N/A')}")
            print(f"   Expires In: {data.get('expires_in', 'N/A')} seconds")
            
            # 解码JWT查看内容
            try:
                import base64
                token_parts = data['access_token'].split('.')
                if len(token_parts) > 1:
                    # 解码payload部分
                    payload_part = token_parts[1]
                    # 添加padding
                    padding = 4 - len(payload_part) % 4
                    if padding != 4:
                        payload_part += '=' * padding
                    
                    decoded = base64.urlsafe_b64decode(payload_part)
                    payload_json = json.loads(decoded)
                    
                    print(f"\n   📋 Token内容:")
                    print(f"      Scope: {payload_json.get('scope', 'N/A')}")
                    print(f"      Applications: {payload_json.get('applications', 'N/A')}")
                    if 'customers' in payload_json:
                        print(f"      Customers: {payload_json.get('customers', 'N/A')}")
            except Exception as e:
                print(f"   ⚠️ 无法解码token: {e}")
            
            return True
        else:
            print(f"❌ 失败: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def main():
    print("=" * 60)
    print("🔐 测试新的OAuth凭证")
    print("=" * 60)
    
    print(f"\nClient ID: {CLIENT_ID}")
    print(f"Client Secret: {CLIENT_SECRET[:20]}...")
    
    # 测试不同的scope
    scopes = [
        "api",
        "customer.read customer.write",
        "customer.read",
        "customer.write",
    ]
    
    results = {}
    for scope in scopes:
        results[scope] = test_oauth(scope)
    
    print("\n" + "=" * 60)
    print("📊 测试结果总结")
    print("=" * 60)
    
    for scope, success in results.items():
        status = "✅" if success else "❌"
        print(f"{status} scope='{scope}'")
    
    print("\n💡 提示:")
    if any(results.values()):
        print("   - 有scope成功，说明凭证有效")
        print("   - 请在.env文件中更新这些凭证")
    else:
        print("   - 所有scope都失败，请检查凭证是否正确")
        print("   - 或者检查这些凭证是否已激活")

if __name__ == "__main__":
    main()

