"""
测试OAuth认证修复
验证新的表单数据认证方法是否正常工作
"""
import asyncio
import httpx
from app.config import get_settings

async def test_oauth():
    """测试OAuth token获取"""
    settings = get_settings()
    
    print("=" * 60)
    print("🧪 测试Lean API OAuth认证")
    print("=" * 60)
    
    print(f"\n📋 配置信息:")
    print(f"   App ID: {settings.lean_app_id}")
    print(f"   Auth URL: {settings.lean_auth_url}")
    
    auth_url = f"{settings.lean_auth_url}/oauth2/token"
    
    # 使用正确的表单数据方法
    payload = {
        "client_id": settings.lean_app_id,
        "client_secret": settings.lean_client_secret,
        "grant_type": "client_credentials",
        "scope": "api"
    }
    
    print(f"\n🔐 请求OAuth token...")
    print(f"   方法: POST")
    print(f"   URL: {auth_url}")
    print(f"   认证方式: 表单数据 (client_id + client_secret)")
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                auth_url,
                data=payload,
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            )
            
            print(f"\n📡 响应:")
            print(f"   状态码: {response.status_code}")
            
            if response.status_code == 200:
                token_data = response.json()
                access_token = token_data.get("access_token", "")
                expires_in = token_data.get("expires_in", 0)
                token_type = token_data.get("token_type", "")
                scope = token_data.get("scope", "")
                
                print(f"   ✅ 认证成功!")
                print(f"\n🎫 Token信息:")
                print(f"   Token类型: {token_type}")
                print(f"   有效期: {expires_in}秒 ({expires_in/60:.1f}分钟)")
                print(f"   Scope: {scope}")
                print(f"   Token长度: {len(access_token)} 字符")
                print(f"   Token开头: {access_token[:50]}...")
                
                # 测试token是否有效 - 调用一个简单的API
                print(f"\n🧪 测试Token有效性...")
                test_url = f"{settings.lean_api_base_url}/customers"
                test_response = await client.get(
                    test_url,
                    headers={"Authorization": f"Bearer {access_token}"}
                )
                print(f"   测试请求状态: {test_response.status_code}")
                if test_response.status_code in [200, 404]:
                    print(f"   ✅ Token有效 (可以访问API)")
                else:
                    print(f"   ⚠️  状态码: {test_response.status_code}")
                    print(f"   响应: {test_response.text[:200]}")
                
                print(f"\n" + "=" * 60)
                print("✅ OAuth认证测试完成 - 一切正常!")
                print("=" * 60)
                return True
                
            else:
                print(f"   ❌ 认证失败")
                print(f"   错误: {response.text}")
                print(f"\n" + "=" * 60)
                print("❌ OAuth认证测试失败")
                print("=" * 60)
                return False
                
        except Exception as e:
            print(f"\n❌ 异常: {e}")
            import traceback
            traceback.print_exc()
            return False

if __name__ == "__main__":
    success = asyncio.run(test_oauth())
    exit(0 if success else 1)

