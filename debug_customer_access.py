#!/usr/bin/env python3
"""
深度调试Customer访问问题
"""
import asyncio
import httpx
import base64

APP_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
CUSTOMER_ID = "42a814c7-5923-44d4-9877-2b79a3352dc6"

async def debug():
    print("=" * 80)
    print("深度调试 Customer 访问权限")
    print("=" * 80)

    # 获取token并解析
    print("\n📍 步骤 1: 获取并解析 Token")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            "https://auth.sandbox.leantech.me/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": APP_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": f"customer.{CUSTOMER_ID}"
            }
        )

        if response.status_code == 200:
            token_data = response.json()
            token = token_data["access_token"]
            print(f"✅ Token 获取成功")

            # 解析JWT token
            parts = token.split('.')
            if len(parts) == 3:
                # 解码payload (添加padding)
                payload = parts[1]
                payload += '=' * (4 - len(payload) % 4)
                try:
                    import json
                    decoded = base64.urlsafe_b64decode(payload)
                    payload_json = json.loads(decoded)
                    print(f"\n   Token Payload:")
                    print(f"   {json.dumps(payload_json, indent=6)}")
                except Exception as e:
                    print(f"   无法解析token: {e}")
        else:
            print(f"❌ Token获取失败: {response.text}")
            return

    # 尝试不同的API endpoint
    print("\n📍 步骤 2: 测试不同的 API Endpoints")

    endpoints = [
        ("GET", f"https://sandbox.leantech.me/customers/v1/{CUSTOMER_ID}", {}),
        ("GET", "https://sandbox.leantech.me/entities/v1", {}),
        ("GET", f"https://sandbox.leantech.me/entities/v1?customer_id={CUSTOMER_ID}", {}),
    ]

    for method, url, params in endpoints:
        print(f"\n   测试: {method} {url}")
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            if method == "GET":
                response = await client.get(
                    url,
                    headers={"Authorization": f"Bearer {token}"},
                    params=params
                )

            print(f"   状态码: {response.status_code}")
            print(f"   Headers: lean-trace-id={response.headers.get('lean-trace-id')}")

            if response.text:
                print(f"   响应: {response.text[:200]}")

    print("\n" + "=" * 80)
    print("💡 可能的原因:")
    print("=" * 80)
    print("""
1. Customer创建后可能需要等待几分钟才能生效
2. Portal展示的是历史数据，但Customer可能已被删除或禁用
3. Sandbox环境的Customer可能有过期时间
4. 需要在Portal重新连接银行来激活Customer

建议操作：
- 使用新创建的Customer ID: 1681c34c-a895-41af-9110-e24b278fd659
- 在Portal手动连接银行
- 立即测试新的Entity ID
""")

if __name__ == "__main__":
    asyncio.run(debug())
