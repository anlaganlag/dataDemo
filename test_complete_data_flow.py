#!/usr/bin/env python3
"""
完整的Data API流程测试
使用刚刚创建的Entity ID
"""
import asyncio
import httpx
import json


APP_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
CUSTOMER_ID = "c5f10924-7300-462e-9376-566c83c8710f"
ENTITY_ID = "8acb1229-7fc0-4ef2-8c76-e45b990b2bff"


async def main():
    print("=" * 80)
    print("🎯 完整Data API流程测试")
    print("=" * 80)
    print(f"Customer ID: {CUSTOMER_ID}")
    print(f"Entity ID: {ENTITY_ID}")
    print("=" * 80)

    # 获取Customer-scoped token
    print("\n📍 步骤 1: 获取Customer Access Token")
    print("-" * 80)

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
            token = response.json()["access_token"]
            print(f"✅ Token获取成功")
            print(f"Token: {token}")
        else:
            print(f"❌ 失败: {response.status_code}")
            return

    # 测试1: 获取Entities列表
    print("\n📍 测试 1: 获取Entities列表")
    print("-" * 80)

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(
            "https://sandbox.leantech.me/entities/v1",
            headers={"Authorization": f"Bearer {token}"}
        )

        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            entities = data.get("data", [])
            print(f"✅ 成功！找到 {len(entities)} 个Entity")

            for entity in entities:
                print(f"\n   Entity:")
                print(f"     ID: {entity.get('id')}")
                print(f"     Bank: {entity.get('bank_identifier')}")
                print(f"     Status: {entity.get('status')}")
        else:
            print(f"⚠️  {response.status_code}: {response.text[:200]}")

    # 测试2: 获取Identity (使用lean-app-token)
    print("\n📍 测试 2: 获取Identity")
    print("-" * 80)

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            "https://sandbox.leantech.me/data/v1/identity",
            headers={
                "lean-app-token": APP_ID,
                "Content-Type": "application/json"
            },
            json={"entity_id": ENTITY_ID}
        )

        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            identity = response.json()
            print(f"✅ 成功！")
            print(f"\n身份信息:")
            print(json.dumps(identity, indent=2, ensure_ascii=False))
        else:
            print(f"⚠️  {response.status_code}: {response.text[:200]}")

    # 测试3: 获取Accounts
    print("\n📍 测试 3: 获取Accounts")
    print("-" * 80)

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            "https://sandbox.leantech.me/data/v1/accounts",
            headers={
                "lean-app-token": APP_ID,
                "Content-Type": "application/json"
            },
            json={"entity_id": ENTITY_ID}
        )

        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            accounts_data = response.json()
            print(f"✅ 成功！")

            # 解析账户数据
            accounts = []
            if isinstance(accounts_data, dict):
                accounts = accounts_data.get("data", [])
            elif isinstance(accounts_data, list):
                accounts = accounts_data

            print(f"\n账户列表 ({len(accounts)} 个):")

            for idx, account in enumerate(accounts, 1):
                print(f"\n账户 {idx}:")
                print(f"  ID: {account.get('id')}")
                print(f"  Name: {account.get('name')}")
                print(f"  Type: {account.get('type')}")

                balance = account.get('balance', {})
                if balance:
                    print(f"  Balance: {balance.get('amount')} {balance.get('currency')}")

                # 保存第一个账户ID用于测试余额
                if idx == 1:
                    first_account_id = account.get('id')
        else:
            print(f"⚠️  {response.status_code}: {response.text[:200]}")
            first_account_id = None

    # 测试4: 获取Balance (如果有账户)
    if first_account_id:
        print("\n📍 测试 4: 获取Account Balance")
        print("-" * 80)

        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.post(
                "https://sandbox.leantech.me/data/v1/balance",
                headers={
                    "lean-app-token": APP_ID,
                    "Content-Type": "application/json"
                },
                json={
                    "entity_id": ENTITY_ID,
                    "account_id": first_account_id
                }
            )

            print(f"状态码: {response.status_code}")

            if response.status_code == 200:
                balance = response.json()
                print(f"✅ 成功！")
                print(f"\n余额信息:")
                print(json.dumps(balance, indent=2, ensure_ascii=False))
            else:
                print(f"⚠️  {response.status_code}: {response.text[:200]}")

    # 测试5: 获取Transactions
    print("\n📍 测试 5: 获取Transactions")
    print("-" * 80)

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(
            "https://sandbox.leantech.me/transactions/v1/list",
            headers={"Authorization": f"Bearer {token}"},
            params={"entity_id": ENTITY_ID}
        )

        print(f"状态码: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            transactions = data.get("data", [])
            print(f"✅ 成功！找到 {len(transactions)} 条交易")

            if transactions:
                print(f"\n最近 5 条交易:")
                for idx, txn in enumerate(transactions[:5], 1):
                    print(f"\n交易 {idx}:")
                    print(f"  ID: {txn.get('id')}")
                    print(f"  Description: {txn.get('description')}")
                    print(f"  Amount: {txn.get('amount')} {txn.get('currency')}")
                    print(f"  Date: {txn.get('posted_date')}")
            else:
                print(f"   暂无交易记录")
        else:
            print(f"⚠️  {response.status_code}: {response.text[:200]}")

    print("\n" + "=" * 80)
    print("📊 测试总结")
    print("=" * 80)
    print("""
✅ 已测试的功能:
   1. Customer Access Token生成
   2. Entities列表获取
   3. Identity数据获取
   4. Accounts数据获取
   5. Balance数据获取
   6. Transactions数据获取

🎉 如果所有测试都返回200，说明集成完全成功！
""")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(main())
