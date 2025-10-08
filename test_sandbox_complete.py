#!/usr/bin/env python3
"""
完整的 Lean Sandbox 测试
直接测试 sandbox.leantech.me API
不需要 Portal 手动操作
"""

import httpx
import asyncio
import json
from app.config import get_settings
from app.lean_client import LeanAPIClient


async def test_sandbox_complete():
    settings = get_settings()
    lean_client = LeanAPIClient()

    print("=" * 80)
    print("Lean Sandbox 完整测试")
    print("=" * 80)
    print(f"Base URL: {settings.lean_api_base_url}")
    print("=" * 80)

    # Step 1: 创建 Customer
    print("\n📍 步骤 1: 创建 Customer")
    try:
        token = await lean_client.get_access_token()

        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.post(
                f"{settings.lean_api_base_url}/customers/v1",
                headers={
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json"
                },
                json={"app_user_id": f"sandbox_test_{int(asyncio.get_event_loop().time())}"}
            )

            if response.status_code in [200, 201]:
                customer = response.json()
                customer_id = customer.get('customer_id') or customer.get('id')
                print(f"✅ Customer 创建成功!")
                print(f"   Customer ID: {customer_id}")
                print(f"   App User ID: {customer.get('app_user_id')}")
            else:
                print(f"❌ 失败: {response.status_code}")
                print(f"   响应: {response.text}")
                return

    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return

    # Step 2: 获取 customer-scoped token
    print(f"\n📍 步骤 2: 获取 Customer-scoped Token")
    try:
        customer_token = await lean_client.get_access_token(customer_id=customer_id)
        print(f"✅ Token 获取成功 (长度: {len(customer_token)})")
    except Exception as e:
        print(f"❌ 错误: {e}")
        return

    # Step 3: 获取可用的银行列表
    print(f"\n📍 步骤 3: 获取 Sandbox 可用银行")
    try:
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.get(
                f"{settings.lean_api_base_url}/data/v1/banks",
                headers={"Authorization": f"Bearer {customer_token}"},
                params={"country": "sa", "sandbox": "true"}
            )

            if response.status_code == 200:
                banks_data = response.json()
                banks = banks_data.get('data', [])
                print(f"✅ 找到 {len(banks)} 个银行")

                for bank in banks[:5]:
                    print(f"   - {bank.get('name')} (ID: {bank.get('identifier')})")

                if banks:
                    mock_bank = next((b for b in banks if 'mock' in b.get('name', '').lower()), banks[0])
                    bank_id = mock_bank['identifier']
                    print(f"\n   选择: {mock_bank['name']} ({bank_id})")
                else:
                    print("⚠️  没有找到银行")
                    return
            else:
                print(f"❌ 失败: {response.status_code}")
                print(f"   响应: {response.text[:500]}")
                return

    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return

    # Step 4: 创建 Link Intent (用于连接银行)
    print(f"\n📍 步骤 4: 创建 Link Intent")
    print("   注意: Sandbox 中，Entity 需要通过 SDK 或 Portal 创建")
    print("   直接 API 创建通常需要额外的认证信息")

    try:
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            # 尝试创建 intent
            response = await client.post(
                f"{settings.lean_api_base_url}/link/v1/intents",
                headers={
                    "Authorization": f"Bearer {customer_token}",
                    "Content-Type": "application/json"
                },
                json={
                    "customer_id": customer_id,
                    "bank_identifier": bank_id,
                    "permissions": ["identity", "accounts", "balance", "transactions"],
                    "sandbox": True
                }
            )

            print(f"   状态: {response.status_code}")
            print(f"   响应: {response.text[:500]}")

            if response.status_code in [200, 201]:
                intent = response.json()
                print(f"✅ Intent 创建成功!")
                print(f"   Intent ID: {intent.get('id')}")
                print(f"   Status: {intent.get('status')}")
            else:
                print(f"⚠️  预期的: Entity 需要用户认证")
                print(f"   这是正常的 - 需要通过 SDK 或 Portal 完成")

    except Exception as e:
        print(f"⚠️  {e}")

    # Step 5: 检查 Customer 信息
    print(f"\n📍 步骤 5: 获取 Customer 信息")
    try:
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.get(
                f"{settings.lean_api_base_url}/customers/v1/customers/{customer_id}",
                headers={"Authorization": f"Bearer {customer_token}"}
            )

            if response.status_code == 200:
                customer_info = response.json()
                print(f"✅ Customer 信息获取成功")
                print(f"   ID: {customer_info.get('id')}")
                print(f"   Status: {customer_info.get('status')}")
                print(f"   Created: {customer_info.get('created_at')}")
            else:
                print(f"⚠️  状态: {response.status_code}")
                print(f"   响应: {response.text[:300]}")

    except Exception as e:
        print(f"❌ 错误: {e}")

    # Step 6: 列出 Customer 的 Entities
    print(f"\n📍 步骤 6: 查询 Customer 的 Entities")
    try:
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.get(
                f"{settings.lean_api_base_url}/data/v1/entities",
                headers={"Authorization": f"Bearer {customer_token}"},
                params={"customer_id": customer_id}
            )

            print(f"   状态: {response.status_code}")

            if response.status_code == 200:
                entities_data = response.json()
                entities = entities_data.get('data', [])
                print(f"✅ 找到 {len(entities)} 个 Entity")

                if entities:
                    for entity in entities:
                        print(f"\n   Entity ID: {entity.get('id')}")
                        print(f"   Bank: {entity.get('bank_identifier')}")
                        print(f"   Status: {entity.get('status')}")
                else:
                    print("   (预期的: 新 Customer 没有 Entity)")
                    print("   需要通过 Portal 或 SDK 连接银行")
            else:
                print(f"   响应: {response.text[:300]}")

    except Exception as e:
        print(f"❌ 错误: {e}")

    print("\n" + "=" * 80)
    print("Sandbox API 测试完成")
    print("=" * 80)

    print(f"\n📊 总结:")
    print(f"   ✅ Customer API - 工作正常")
    print(f"   ✅ Token 生成 - 工作正常")
    print(f"   ✅ Banks API - 工作正常")
    print(f"   ⚠️  Entity 创建 - 需要通过 Portal/SDK")

    print(f"\n💡 下一步:")
    print(f"   1. 在 Portal 中找到 Customer: {customer_id}")
    print(f"   2. 手动连接 Mock Bank")
    print(f"   3. 然后使用后端 API 查询数据")

    print(f"\n📋 测试命令:")
    print(f"   curl http://127.0.0.1:8000/api/customers/{customer_id}/entities")
    print(f"   curl http://127.0.0.1:8000/api/accounts/{customer_id}")
    print(f"   curl http://127.0.0.1:8000/api/transactions/{customer_id}")


if __name__ == "__main__":
    asyncio.run(test_sandbox_complete())
