#!/usr/bin/env python3
"""
Lean Sandbox 完整流程测试
按照官方API文档进行测试
"""
import asyncio
import httpx
import json


# 配置
APP_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
AUTH_URL = "https://auth.sandbox.leantech.me"
API_URL = "https://sandbox.leantech.me"


async def test_full_flow():
    print("=" * 80)
    print("Lean Sandbox 完整流程测试")
    print("=" * 80)

    # 步骤 1: 获取 API Token
    print("\n📍 步骤 1: 获取 API Token (scope=api)")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{AUTH_URL}/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": APP_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": "api"
            }
        )

        if response.status_code == 200:
            token_data = response.json()
            api_token = token_data["access_token"]
            print(f"✅ API Token 获取成功")
            print(f"   Token: {api_token[:50]}...")
        else:
            print(f"❌ 失败: {response.status_code}")
            print(f"   响应: {response.text}")
            return

    # 步骤 2: 创建 Customer
    print("\n📍 步骤 2: 创建 Customer")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{API_URL}/customers/v1",
            headers={
                "Authorization": f"Bearer {api_token}",
                "Content-Type": "application/json"
            },
            json={"app_user_id": f"sandbox_user_{int(__import__('time').time())}"}
        )

        if response.status_code in [200, 201]:
            customer = response.json()
            customer_id = customer.get("customer_id") or customer.get("id")
            app_user_id = customer.get("app_user_id")
            print(f"✅ Customer 创建成功")
            print(f"   Customer ID: {customer_id}")
            print(f"   App User ID: {app_user_id}")
        else:
            print(f"❌ 失败: {response.status_code}")
            print(f"   响应: {response.text}")
            return

    # 步骤 3: 获取 Customer-scoped Token
    print(f"\n📍 步骤 3: 获取 Customer-scoped Token")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{AUTH_URL}/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": APP_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": f"customer.{customer_id}"
            }
        )

        if response.status_code == 200:
            token_data = response.json()
            customer_token = token_data["access_token"]
            print(f"✅ Customer Token 获取成功")
            print(f"   Token: {customer_token[:50]}...")
        else:
            print(f"❌ 失败: {response.status_code}")
            print(f"   响应: {response.text}")
            return

    # 步骤 4: 提示在 Portal 连接银行
    print(f"\n📍 步骤 4: 在 Portal 连接银行")
    print(f"   ⚠️  需要手动操作:")
    print(f"   1. 访问: https://dev.leantech.me")
    print(f"   2. 使用以下配置:")
    print(f"      Lean.connect({{")
    print(f"        app_token: '{APP_ID}',")
    print(f"        customer_id: '{customer_id}',")
    print(f"        permissions: ['identity','accounts','transactions','balance'],")
    print(f"        sandbox: true")
    print(f"      }})")
    print(f"   3. 选择 Lean Mock Bank")
    print(f"   4. 登录: sanakemmer9923 / zLJxcoBq")
    print(f"   5. 完成连接后，获取 Entity ID")

    # 等待用户输入 Entity ID
    print(f"\n   完成连接后，请输入 Entity ID (或按回车跳过):")
    try:
        entity_id = input("   Entity ID: ").strip()
    except:
        entity_id = ""

    if not entity_id:
        print(f"\n   ⏭️  跳过 Entity 测试")
        print(f"\n" + "=" * 80)
        print(f"✅ 测试完成 (部分)")
        print(f"=" * 80)
        print(f"\n📝 保存的信息:")
        print(f"   Customer ID: {customer_id}")
        print(f"   App User ID: {app_user_id}")
        print(f"\n💡 下次测试时，可以直接使用:")
        print(f"   python test_sandbox_with_entity.py {customer_id} <entity_id>")
        return

    # 步骤 5: 获取 Identity
    print(f"\n📍 步骤 5: 获取 Identity")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{API_URL}/data/v1/identity",
            headers={
                "lean-app-token": APP_ID,
                "Content-Type": "application/json"
            },
            json={"entity_id": entity_id}
        )

        if response.status_code == 200:
            identity = response.json()
            print(f"✅ Identity 获取成功")
            print(f"   响应: {json.dumps(identity, indent=2, ensure_ascii=False)[:200]}...")
        else:
            print(f"⚠️  状态码: {response.status_code}")
            print(f"   响应: {response.text}")

    # 步骤 6: 获取 Accounts
    print(f"\n📍 步骤 6: 获取 Accounts")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{API_URL}/data/v1/accounts",
            headers={
                "lean-app-token": APP_ID,
                "Content-Type": "application/json"
            },
            json={"entity_id": entity_id}
        )

        if response.status_code == 200:
            accounts = response.json()
            print(f"✅ Accounts 获取成功")
            print(f"   响应: {json.dumps(accounts, indent=2, ensure_ascii=False)[:300]}...")

            # 提取第一个账户ID用于测试余额
            account_id = None
            if isinstance(accounts, dict) and "data" in accounts:
                accts = accounts.get("data", [])
                if accts and len(accts) > 0:
                    account_id = accts[0].get("id")
            elif isinstance(accounts, list) and len(accounts) > 0:
                account_id = accounts[0].get("id")

            if account_id:
                # 步骤 7: 获取 Balance
                print(f"\n📍 步骤 7: 获取 Balance (Account: {account_id})")
                async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
                    response = await client.post(
                        f"{API_URL}/data/v1/balance",
                        headers={
                            "lean-app-token": APP_ID,
                            "Content-Type": "application/json"
                        },
                        json={
                            "entity_id": entity_id,
                            "account_id": account_id
                        }
                    )

                    if response.status_code == 200:
                        balance = response.json()
                        print(f"✅ Balance 获取成功")
                        print(f"   响应: {json.dumps(balance, indent=2, ensure_ascii=False)}")
                    else:
                        print(f"⚠️  状态码: {response.status_code}")
                        print(f"   响应: {response.text}")
        else:
            print(f"⚠️  状态码: {response.status_code}")
            print(f"   响应: {response.text}")

    print(f"\n" + "=" * 80)
    print(f"✅ 测试完成!")
    print(f"=" * 80)
    print(f"\n📊 测试摘要:")
    print(f"   Customer ID: {customer_id}")
    print(f"   App User ID: {app_user_id}")
    print(f"   Entity ID: {entity_id}")


if __name__ == "__main__":
    asyncio.run(test_full_flow())
