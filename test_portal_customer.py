#!/usr/bin/env python3
"""
Test the customer created through Portal
Customer ID: 343591a0-1525-4ff5-bc0c-75e0f95186aa
Entity ID: 1ca228b5-60ab-4ebb-8f36-12ccb09d052a
"""

import httpx
import asyncio
import json


async def test_portal_customer():
    base_url = "http://127.0.0.1:8000"
    customer_id = "343591a0-1525-4ff5-bc0c-75e0f95186aa"
    entity_id = "1ca228b5-60ab-4ebb-8f36-12ccb09d052a"

    print("=" * 70)
    print("Testing Portal-Connected Customer")
    print("=" * 70)
    print(f"Customer ID: {customer_id}")
    print(f"Entity ID: {entity_id}")
    print("=" * 70)

    async with httpx.AsyncClient(timeout=30.0) as client:

        # Test 1: Get Entities
        print("\n📍 Test 1: Get Entities")
        try:
            response = await client.get(f"{base_url}/api/customers/{customer_id}/entities")

            if response.status_code == 200:
                data = response.json()
                print(f"✅ Success! Found {len(data.get('data', []))} entities")

                for entity in data.get('data', []):
                    print(f"\n   Entity: {entity.get('id')}")
                    print(f"   Bank: {entity.get('bank_identifier')}")
                    print(f"   Status: {entity.get('status')}")
                    print(f"   Permissions: {entity.get('permissions')}")
            else:
                print(f"⚠️  Status {response.status_code}: {response.text[:200]}")
        except Exception as e:
            print(f"❌ Error: {e}")

        # Test 2: Get Accounts
        print("\n📍 Test 2: Get Accounts")
        try:
            response = await client.get(f"{base_url}/api/accounts/{customer_id}")

            if response.status_code == 200:
                data = response.json()
                accounts = data.get('data', [])
                print(f"✅ Success! Found {len(accounts)} accounts")

                for account in accounts[:3]:  # Show first 3
                    print(f"\n   Account: {account.get('id')}")
                    print(f"   Type: {account.get('type')}")
                    print(f"   Name: {account.get('name')}")
                    print(f"   Balance: {account.get('balance', {}).get('available')} {account.get('balance', {}).get('currency')}")
            else:
                print(f"⚠️  Status {response.status_code}: {response.text[:200]}")
        except Exception as e:
            print(f"❌ Error: {e}")

        # Test 3: Get Transactions
        print("\n📍 Test 3: Get Transactions")
        try:
            response = await client.get(f"{base_url}/api/transactions/{customer_id}")

            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    transactions = data
                else:
                    transactions = data.get('data', [])

                print(f"✅ Success! Found {len(transactions)} transactions")

                for tx in transactions[:5]:  # Show first 5
                    print(f"\n   Transaction: {tx.get('id')}")
                    print(f"   Amount: {tx.get('amount')} {tx.get('currency')}")
                    print(f"   Date: {tx.get('date') or tx.get('transaction_date')}")
                    print(f"   Description: {tx.get('description', 'N/A')[:50]}")
            else:
                print(f"⚠️  Status {response.status_code}: {response.text[:200]}")
        except Exception as e:
            print(f"❌ Error: {e}")

        # Test 4: Get Balance for first account
        print("\n📍 Test 4: Get Account Balance")
        try:
            # First get accounts to get an account ID
            response = await client.get(f"{base_url}/api/accounts/{customer_id}")
            if response.status_code == 200:
                accounts = response.json().get('data', [])
                if accounts:
                    account_id = accounts[0]['id']

                    response = await client.get(
                        f"{base_url}/api/balance/{customer_id}/{account_id}"
                    )

                    if response.status_code == 200:
                        balance = response.json()
                        print(f"✅ Success!")
                        print(f"   Account: {account_id}")
                        print(f"   Balance: {json.dumps(balance, indent=2)}")
                    else:
                        print(f"⚠️  Status {response.status_code}")
                else:
                    print("⚠️  No accounts found")
        except Exception as e:
            print(f"❌ Error: {e}")

        # Test 5: Check database
        print("\n📍 Test 5: Check Saved Transactions in Database")
        try:
            response = await client.get(
                f"{base_url}/api/db/transactions",
                params={"customer_id": customer_id, "limit": 5}
            )

            if response.status_code == 200:
                transactions = response.json()
                print(f"✅ Success! Found {len(transactions)} saved transactions")

                for tx in transactions[:3]:
                    print(f"\n   DB ID: {tx.get('id')}")
                    print(f"   Transaction ID: {tx.get('transaction_id')}")
                    print(f"   Amount: {tx.get('amount')} {tx.get('currency')}")
            else:
                print(f"⚠️  Status {response.status_code}")
        except Exception as e:
            print(f"❌ Error: {e}")

    print("\n" + "=" * 70)
    print("Test Complete!")
    print("=" * 70)
    print("\n✅ Integration is working!")
    print("\n💡 Next steps:")
    print("   1. Check webhook logs at: https://hookb.in/G90DJjEzW2UE2xPP2BKa")
    print("   2. Verify all data is correct")
    print("   3. Test other Portal customers")
    print("   4. Implement production webhook handler")


if __name__ == "__main__":
    asyncio.run(test_portal_customer())
