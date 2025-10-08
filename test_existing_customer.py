#!/usr/bin/env python3
"""
使用已有Customer ID进行沙盒测试
Customer ID: 42a814c7-5923-44d4-9877-2b79a3352dc6
"""
import asyncio
import httpx
from app.lean_client import LeanAPIClient
from app.config import get_settings


async def test_existing_customer():
    customer_id = "42a814c7-5923-44d4-9877-2b79a3352dc6"
    settings = get_settings()
    lean_client = LeanAPIClient()

    print("=" * 80)
    print(f"Lean Sandbox 测试 - Customer ID: {customer_id}")
    print("=" * 80)
    print(f"Base URL: {settings.lean_api_base_url}")
    print("=" * 80)

    try:
        # 步骤 1: 获取 Customer-scoped Token
        print(f"\n📍 步骤 1: 获取 Customer-scoped Token")
        customer_token = await lean_client.get_access_token(customer_id=customer_id)
        print(f"✅ Token 获取成功 (长度: {len(customer_token)})")

        # 步骤 2: 获取 Customer 信息
        print(f"\n📍 步骤 2: 获取 Customer 信息")
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.get(
                f"{settings.lean_api_base_url}/customers/v1/{customer_id}",
                headers={"Authorization": f"Bearer {customer_token}"}
            )

            if response.status_code == 200:
                customer_info = response.json()
                print(f"✅ Customer 信息:")
                print(f"   ID: {customer_info.get('customer_id')}")
                print(f"   App User ID: {customer_info.get('app_user_id')}")
                print(f"   Created: {customer_info.get('created_at')}")
            else:
                print(f"❌ 失败: {response.status_code}")
                print(f"   响应: {response.text}")

        # 步骤 3: 获取 Entities (已连接的银行)
        print(f"\n📍 步骤 3: 获取 Entities (已连接的银行)")
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.get(
                f"{settings.lean_api_base_url}/entities/v1",
                headers={"Authorization": f"Bearer {customer_token}"}
            )

            if response.status_code == 200:
                data = response.json()
                entities = data.get('data', [])
                print(f"✅ 找到 {len(entities)} 个 Entity:")

                for entity in entities:
                    print(f"\n   Entity ID: {entity.get('id')}")
                    print(f"   Bank ID: {entity.get('bank_identifier')}")
                    print(f"   Status: {entity.get('status')}")
                    print(f"   Created: {entity.get('created_at')}")

                    # 为每个Entity获取账户
                    entity_id = entity.get('id')
                    await get_accounts(entity_id, customer_token, settings)

            else:
                print(f"⚠️  状态码: {response.status_code}")
                print(f"   响应: {response.text}")

        # 步骤 4: 获取可用的银行列表 (使用API token)
        print(f"\n📍 步骤 4: 获取 Sandbox 可用银行")
        api_token = await lean_client.get_access_token()

        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.get(
                f"{settings.lean_api_base_url}/banks/v2/list?country=SA",
                headers={"Authorization": f"Bearer {api_token}"}
            )

            if response.status_code == 200:
                data = response.json()
                banks = data.get('data', [])
                print(f"✅ 找到 {len(banks)} 个银行:")
                for bank in banks[:5]:  # 只显示前5个
                    print(f"   - {bank.get('display_name')} ({bank.get('bank_id')})")
            else:
                print(f"⚠️  状态码: {response.status_code}")
                print(f"   响应: {response.text}")

        # 步骤 5: 生成 Lean Connect 配置
        print(f"\n📍 步骤 5: Lean Connect 配置")
        print(f"✅ 前端连接配置:")
        print(f"   App Token: {settings.lean_app_id}")
        print(f"   Customer ID: {customer_id}")
        print(f"   Sandbox: true")
        print(f"\n   使用以下配置在Portal手动连接:")
        print(f"   URL: https://dev.leantech.me")
        print(f"   Mock Bank账号: sanakemmer9923")
        print(f"   Mock Bank密码: zLJxcoBq")

    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()

    finally:
        await lean_client.close()

    print("\n" + "=" * 80)
    print("✅ 测试完成!")
    print("=" * 80)


async def get_accounts(entity_id: str, token: str, settings):
    """获取Entity的账户和交易"""
    print(f"\n   📊 获取 Entity {entity_id} 的账户:")

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        # 获取账户
        response = await client.get(
            f"{settings.lean_api_base_url}/accounts/v1/list",
            headers={"Authorization": f"Bearer {token}"},
            params={"entity_id": entity_id}
        )

        if response.status_code == 200:
            data = response.json()
            accounts = data.get('data', [])
            print(f"      找到 {len(accounts)} 个账户:")

            for account in accounts:
                print(f"\n      Account ID: {account.get('id')}")
                print(f"      Type: {account.get('type')}")
                print(f"      Name: {account.get('name')}")
                balance = account.get('balance', {})
                print(f"      Balance: {balance.get('amount')} {balance.get('currency')}")

                # 获取交易
                account_id = account.get('id')
                await get_transactions(account_id, token, settings)
        else:
            print(f"      ⚠️  获取账户失败: {response.status_code}")


async def get_transactions(account_id: str, token: str, settings):
    """获取账户交易"""
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(
            f"{settings.lean_api_base_url}/transactions/v1/list",
            headers={"Authorization": f"Bearer {token}"},
            params={"account_id": account_id}
        )

        if response.status_code == 200:
            data = response.json()
            transactions = data.get('data', [])
            print(f"      Transactions: {len(transactions)} 条")

            if transactions:
                print(f"      最近3条交易:")
                for txn in transactions[:3]:
                    print(f"        - {txn.get('description')}: {txn.get('amount')} {txn.get('currency')}")
        else:
            print(f"      ⚠️  获取交易失败: {response.status_code}")


if __name__ == "__main__":
    asyncio.run(test_existing_customer())
