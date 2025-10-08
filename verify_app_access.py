#!/usr/bin/env python3
"""
验证App ID是否能访问Customer
"""
import asyncio
import httpx

APP_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
CUSTOMER_ID = "42a814c7-5923-44d4-9877-2b79a3352dc6"
ENTITY_ID = "858f8f1d-99e1-4f9b-9df0-76cbaa9be91e"

async def verify():
    print("=" * 80)
    print("验证App ID访问权限")
    print("=" * 80)
    print(f"App ID: {APP_ID}")
    print(f"Customer ID: {CUSTOMER_ID}")
    print(f"Entity ID: {ENTITY_ID}")
    print("=" * 80)

    # 测试1: 获取API token
    print("\n📍 测试 1: 获取 API Token")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            "https://auth.sandbox.leantech.me/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": APP_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": "api"
            }
        )

        if response.status_code == 200:
            api_token = response.json()["access_token"]
            print(f"✅ API Token 获取成功")
        else:
            print(f"❌ 失败: {response.status_code} - {response.text}")
            return

    # 测试2: 获取Customer-scoped token
    print(f"\n📍 测试 2: 获取 Customer-scoped Token")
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
            customer_token = response.json()["access_token"]
            print(f"✅ Customer Token 获取成功")
            print(f"   注意: Token能获取成功，但不代表有权限访问数据")
        else:
            print(f"❌ 失败: {response.status_code} - {response.text}")
            return

    # 测试3: 尝试获取Customer信息
    print(f"\n📍 测试 3: 获取 Customer 信息")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(
            f"https://sandbox.leantech.me/customers/v1/{CUSTOMER_ID}",
            headers={"Authorization": f"Bearer {customer_token}"}
        )

        print(f"   状态码: {response.status_code}")
        if response.status_code == 200:
            print(f"✅ 有权限访问")
            print(f"   数据: {response.json()}")
        elif response.status_code == 401:
            print(f"❌ 401 未授权")
            print(f"   ⚠️  这个Customer不属于当前App ID")
        else:
            print(f"⚠️  响应: {response.text}")

    # 测试4: 尝试获取Entities
    print(f"\n📍 测试 4: 获取 Entities 列表")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(
            "https://sandbox.leantech.me/entities/v1",
            headers={"Authorization": f"Bearer {customer_token}"}
        )

        print(f"   状态码: {response.status_code}")
        if response.status_code == 200:
            print(f"✅ 有权限访问")
            entities = response.json().get("data", [])
            print(f"   找到 {len(entities)} 个Entity")
            for entity in entities:
                print(f"   - {entity.get('id')} ({entity.get('bank_identifier')})")
        elif response.status_code == 401:
            print(f"❌ 401 未授权")
            print(f"   ⚠️  这个Customer不属于当前App ID")
        else:
            print(f"⚠️  响应: {response.text}")

    # 测试5: 使用lean-app-token header访问数据API
    print(f"\n📍 测试 5: 使用 lean-app-token 获取 Accounts")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            "https://sandbox.leantech.me/data/v1/accounts",
            headers={
                "lean-app-token": APP_ID,
                "Content-Type": "application/json"
            },
            json={"entity_id": ENTITY_ID}
        )

        print(f"   状态码: {response.status_code}")
        if response.status_code == 200:
            print(f"✅ 有权限访问")
            print(f"   数据: {response.json()}")
        elif response.status_code == 401:
            print(f"❌ 401 未授权")
            print(f"   ⚠️  这个Entity不属于当前App ID")
        else:
            print(f"⚠️  响应: {response.text}")

    print("\n" + "=" * 80)
    print("📊 结论")
    print("=" * 80)
    print("""
如果所有测试都返回401，说明：
- Customer 42a814c7-5923-44d4-9877-2b79a3352dc6 是用其他App ID创建的
- 当前App ID 826e0733-718b-473a-a563-fa5b7965604b 无权访问
- 你在Portal看到的数据是用其他App ID登录查看的

解决方案：
1. 检查Portal当前登录的App ID是否正确
2. 或者使用新创建的Customer ID: 1681c34c-a895-41af-9110-e24b278fd659
   在Portal连接银行获取新的Entity ID进行测试
""")

if __name__ == "__main__":
    asyncio.run(verify())
