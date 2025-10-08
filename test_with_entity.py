#!/usr/bin/env python3
"""
使用已有Entity ID测试完整流程
"""
import asyncio
import httpx
import json
import sys


# 配置
APP_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
AUTH_URL = "https://auth.sandbox.leantech.me"
API_URL = "https://sandbox.leantech.me"


async def test_with_entity(customer_id: str, entity_id: str):
    print("=" * 80)
    print("Lean Sandbox Entity 数据测试")
    print("=" * 80)
    print(f"Customer ID: {customer_id}")
    print(f"Entity ID: {entity_id}")
    print("=" * 80)

    # 步骤 1: 获取 Customer-scoped Token
    print("\n📍 步骤 1: 获取 Customer-scoped Token")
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
            print(f"✅ Token 获取成功")
            print(f"   Token: {customer_token[:50]}...")
        else:
            print(f"❌ 失败: {response.status_code}")
            print(f"   响应: {response.text}")
            return

    # 步骤 2: 获取 Identity
    print(f"\n📍 步骤 2: 获取 Identity (Entity: {entity_id})")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{API_URL}/data/v1/identity",
            headers={
                "lean-app-token": APP_ID,
                "Content-Type": "application/json"
            },
            json={"entity_id": entity_id}
        )

        print(f"   状态码: {response.status_code}")
        if response.status_code == 200:
            identity = response.json()
            print(f"✅ Identity 获取成功")
            print(f"\n   数据:")
            print(json.dumps(identity, indent=4, ensure_ascii=False))
        else:
            print(f"⚠️  响应: {response.text}")

    # 步骤 3: 获取 Accounts
    print(f"\n📍 步骤 3: 获取 Accounts (Entity: {entity_id})")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{API_URL}/data/v1/accounts",
            headers={
                "lean-app-token": APP_ID,
                "Content-Type": "application/json"
            },
            json={"entity_id": entity_id}
        )

        print(f"   状态码: {response.status_code}")
        if response.status_code == 200:
            accounts_data = response.json()
            print(f"✅ Accounts 获取成功")
            print(f"\n   数据:")
            print(json.dumps(accounts_data, indent=4, ensure_ascii=False))

            # 提取账户ID用于余额查询
            accounts = []
            if isinstance(accounts_data, dict):
                accounts = accounts_data.get("data", []) or accounts_data.get("accounts", [])
            elif isinstance(accounts_data, list):
                accounts = accounts_data

            if accounts:
                print(f"\n   📊 找到 {len(accounts)} 个账户")
                for idx, account in enumerate(accounts):
                    account_id = account.get("id") or account.get("account_id")
                    account_name = account.get("name") or account.get("account_name")
                    account_type = account.get("type") or account.get("account_type")
                    print(f"\n   账户 {idx + 1}:")
                    print(f"     ID: {account_id}")
                    print(f"     Name: {account_name}")
                    print(f"     Type: {account_type}")

                    # 获取第一个账户的余额
                    if idx == 0 and account_id:
                        await get_balance(entity_id, account_id)
            else:
                print(f"   ⚠️  没有找到账户")
        else:
            print(f"⚠️  响应: {response.text}")

    # 步骤 4: 获取 Transactions (使用 Authorization header)
    print(f"\n📍 步骤 4: 获取 Transactions")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(
            f"{API_URL}/transactions/v1/list",
            headers={"Authorization": f"Bearer {customer_token}"},
            params={"entity_id": entity_id}
        )

        print(f"   状态码: {response.status_code}")
        if response.status_code == 200:
            transactions_data = response.json()
            print(f"✅ Transactions 获取成功")

            transactions = transactions_data.get("data", [])
            print(f"\n   找到 {len(transactions)} 条交易")

            if transactions:
                print(f"\n   最近 5 条交易:")
                for idx, txn in enumerate(transactions[:5]):
                    print(f"\n   交易 {idx + 1}:")
                    print(f"     ID: {txn.get('id')}")
                    print(f"     Description: {txn.get('description')}")
                    print(f"     Amount: {txn.get('amount')} {txn.get('currency')}")
                    print(f"     Date: {txn.get('posted_date')}")
        else:
            print(f"⚠️  响应: {response.text}")

    # 步骤 5: 获取 Entities 列表
    print(f"\n📍 步骤 5: 获取 Entities 列表")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(
            f"{API_URL}/entities/v1",
            headers={"Authorization": f"Bearer {customer_token}"}
        )

        print(f"   状态码: {response.status_code}")
        if response.status_code == 200:
            entities_data = response.json()
            print(f"✅ Entities 获取成功")

            entities = entities_data.get("data", [])
            print(f"\n   找到 {len(entities)} 个 Entity")

            for idx, entity in enumerate(entities):
                print(f"\n   Entity {idx + 1}:")
                print(f"     ID: {entity.get('id')}")
                print(f"     Bank: {entity.get('bank_identifier')}")
                print(f"     Status: {entity.get('status')}")
                print(f"     Created: {entity.get('created_at')}")
        else:
            print(f"⚠️  响应: {response.text}")

    print(f"\n" + "=" * 80)
    print(f"✅ 测试完成!")
    print(f"=" * 80)


async def get_balance(entity_id: str, account_id: str):
    """获取账户余额"""
    print(f"\n   📍 获取 Balance (Account: {account_id})")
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

        print(f"     状态码: {response.status_code}")
        if response.status_code == 200:
            balance = response.json()
            print(f"     ✅ Balance 数据:")
            print(json.dumps(balance, indent=6, ensure_ascii=False))
        else:
            print(f"     ⚠️  响应: {response.text}")


if __name__ == "__main__":
    # 默认值
    customer_id = "1681c34c-a895-41af-9110-e24b278fd659"
    entity_id = "858f8f1d-99e1-4f9b-9df0-76cbaa9be91e"

    # 从命令行参数读取
    if len(sys.argv) > 1:
        customer_id = sys.argv[1]
    if len(sys.argv) > 2:
        entity_id = sys.argv[2]

    asyncio.run(test_with_entity(customer_id, entity_id))
