"""
Test remaining Data API endpoints with correct parameters
"""
import asyncio
import httpx
from app.config import get_settings
from app.lean_client import LeanAPIClient
import json

PORTAL_ENTITY_ID = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"


async def test_remaining_endpoints():
    """Test balance and transactions with account_id"""
    settings = get_settings()
    client = LeanAPIClient()

    print("=" * 80)
    print(f"🧪 Testing remaining Data API endpoints")
    print(f"   Entity ID: {PORTAL_ENTITY_ID}")
    print("=" * 80)

    try:
        api_token = await client.get_access_token()
        print(f"\n✅ API Token obtained (scope: api)")

        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as http_client:

            # First, get accounts to extract account_ids
            print("\n" + "=" * 80)
            print("Step 1: Getting accounts to extract account_ids")
            print("=" * 80)
            accounts_resp = await http_client.post(
                f"{settings.lean_api_base_url}/data/v1/accounts",
                json={"entity_id": PORTAL_ENTITY_ID},
                headers={
                    "Authorization": f"Bearer {api_token}",
                    "Content-Type": "application/json"
                }
            )

            if accounts_resp.status_code != 200:
                print(f"❌ Failed to get accounts: {accounts_resp.text}")
                return

            accounts = accounts_resp.json().get('payload', {}).get('accounts', [])
            print(f"✅ Found {len(accounts)} accounts:")
            for acc in accounts:
                print(f"   - {acc['name']}: {acc['account_id']}")

            if not accounts:
                print("❌ No accounts found")
                return

            # Test with first account
            test_account_id = accounts[0]['account_id']
            print(f"\n📌 Using account_id: {test_account_id}")

            # Test 1: Balance with single account_id (string)
            print("\n" + "=" * 80)
            print("Test 1: POST /data/v1/balance (single account_id as string)")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/balance",
                    json={
                        "entity_id": PORTAL_ENTITY_ID,
                        "account_id": test_account_id  # Single string
                    },
                    headers={
                        "Authorization": f"Bearer {api_token}",
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ SUCCESS!")
                    print(f"   Response: {json.dumps(response.json(), indent=6)}")
                else:
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 2: Balance with array of account_ids
            print("\n" + "=" * 80)
            print("Test 2: POST /data/v1/balance (multiple account_ids as array)")
            print("=" * 80)
            try:
                all_account_ids = [acc['account_id'] for acc in accounts]
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/balance",
                    json={
                        "entity_id": PORTAL_ENTITY_ID,
                        "account_id": all_account_ids  # Array
                    },
                    headers={
                        "Authorization": f"Bearer {api_token}",
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ SUCCESS!")
                    data = response.json()
                    balances = data.get('payload', {}).get('accounts', [])
                    print(f"   Found {len(balances)} account balances:")
                    for bal in balances:
                        print(f"      - Account {bal.get('account_id')}: {bal.get('balance')} {bal.get('currency_code')}")
                else:
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 3: Transactions with single account_id
            print("\n" + "=" * 80)
            print("Test 3: POST /data/v1/transactions (single account_id)")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/transactions",
                    json={
                        "entity_id": PORTAL_ENTITY_ID,
                        "account_id": test_account_id
                    },
                    headers={
                        "Authorization": f"Bearer {api_token}",
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ SUCCESS!")
                    data = response.json()
                    transactions = data.get('payload', {}).get('transactions', [])
                    print(f"   Found {len(transactions)} transactions")
                    for i, tx in enumerate(transactions[:5], 1):
                        print(f"      {i}. {tx.get('description')}: {tx.get('amount')} {tx.get('currency_code')} ({tx.get('posted_date')})")
                    if len(transactions) > 5:
                        print(f"      ... and {len(transactions) - 5} more")
                else:
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 4: Transactions with array of account_ids
            print("\n" + "=" * 80)
            print("Test 4: POST /data/v1/transactions (multiple account_ids)")
            print("=" * 80)
            try:
                all_account_ids = [acc['account_id'] for acc in accounts]
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/transactions",
                    json={
                        "entity_id": PORTAL_ENTITY_ID,
                        "account_id": all_account_ids
                    },
                    headers={
                        "Authorization": f"Bearer {api_token}",
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ SUCCESS!")
                    data = response.json()
                    transactions = data.get('payload', {}).get('transactions', [])
                    print(f"   Found {len(transactions)} total transactions across all accounts")
                    for i, tx in enumerate(transactions[:5], 1):
                        print(f"      {i}. {tx.get('description')}: {tx.get('amount')} {tx.get('currency_code')}")
                    if len(transactions) > 5:
                        print(f"      ... and {len(transactions) - 5} more")
                else:
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 5: Try different entity endpoints
            print("\n" + "=" * 80)
            print("Test 5: Finding correct entities endpoint")
            print("=" * 80)

            entity_paths = [
                "/entities/v1",
                "/connect/v1/entities",
                "/data/v1/entities",
                f"/entities/v1/{PORTAL_ENTITY_ID}",
            ]

            for path in entity_paths:
                try:
                    print(f"\n   Trying: GET {path}")
                    response = await http_client.get(
                        f"{settings.lean_api_base_url}{path}",
                        headers={"Authorization": f"Bearer {api_token}"}
                    )
                    print(f"   Status: {response.status_code}")
                    if response.status_code == 200:
                        print(f"   ✅ SUCCESS!")
                        print(f"   Response: {json.dumps(response.json(), indent=6)[:500]}")
                        break
                    else:
                        print(f"   {response.status_code}: {response.text[:100]}")
                except Exception as e:
                    print(f"   Error: {e}")

        print("\n" + "=" * 80)
        print("✅ All tests completed!")
        print("=" * 80)

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(test_remaining_endpoints())
