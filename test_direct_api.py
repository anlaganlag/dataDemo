#!/usr/bin/env python3
"""
Direct Lean API test for Portal customer
"""

import httpx
import asyncio
from app.config import get_settings
from app.lean_client import LeanAPIClient


async def test_direct_api():
    settings = get_settings()
    client = LeanAPIClient()

    customer_id = "343591a0-1525-4ff5-bc0c-75e0f95186aa"
    entity_id = "1ca228b5-60ab-4ebb-8f36-12ccb09d052a"

    print("=" * 70)
    print("Direct Lean API Test")
    print("=" * 70)

    # Get customer-scoped token
    print("\n📍 Getting customer-scoped token...")
    try:
        token = await client.get_access_token(customer_id=customer_id)
        print(f"✅ Token obtained (length: {len(token)})")
    except Exception as e:
        print(f"❌ Failed: {e}")
        return

    async with httpx.AsyncClient(timeout=30.0) as http_client:

        # Test 1: Get Entity details
        print(f"\n📍 Test 1: Get Entity Details")
        try:
            response = await http_client.get(
                f"{settings.lean_api_base_url}/data/v1/entities/{entity_id}",
                headers={"Authorization": f"Bearer {token}"}
            )

            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Entity found!")
                print(f"   ID: {data.get('id')}")
                print(f"   Status: {data.get('status')}")
                print(f"   Bank: {data.get('bank_identifier')}")
                print(f"   Permissions: {data.get('permissions')}")
            else:
                print(f"Response: {response.text[:300]}")
        except Exception as e:
            print(f"❌ Error: {e}")

        # Test 2: Get Accounts
        print(f"\n📍 Test 2: Get Accounts")
        try:
            response = await http_client.get(
                f"{settings.lean_api_base_url}/data/v1/accounts",
                headers={"Authorization": f"Bearer {token}"},
                params={"entity_id": entity_id}
            )

            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                accounts = data.get('data', [])
                print(f"✅ Found {len(accounts)} accounts")

                for account in accounts[:3]:
                    print(f"\n   Account: {account.get('id')}")
                    print(f"   Type: {account.get('type')}")
                    print(f"   Name: {account.get('name')}")
                    if 'balance' in account:
                        print(f"   Balance: {account['balance'].get('available')} {account['balance'].get('currency')}")
            else:
                print(f"Response: {response.text[:300]}")
        except Exception as e:
            print(f"❌ Error: {e}")

        # Test 3: Get Transactions
        print(f"\n📍 Test 3: Get Transactions")
        try:
            response = await http_client.get(
                f"{settings.lean_api_base_url}/data/v1/transactions",
                headers={"Authorization": f"Bearer {token}"},
                params={"entity_id": entity_id}
            )

            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                transactions = data.get('data', [])
                print(f"✅ Found {len(transactions)} transactions")

                for tx in transactions[:5]:
                    print(f"\n   ID: {tx.get('id')}")
                    print(f"   Amount: {tx.get('amount')} {tx.get('currency')}")
                    print(f"   Date: {tx.get('date')}")
                    print(f"   Description: {tx.get('description', 'N/A')[:50]}")
            else:
                print(f"Response: {response.text[:300]}")
        except Exception as e:
            print(f"❌ Error: {e}")

    print("\n" + "=" * 70)
    print("Direct API Test Complete!")
    print("=" * 70)


if __name__ == "__main__":
    asyncio.run(test_direct_api())
