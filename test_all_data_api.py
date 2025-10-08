"""
Test all Data API endpoints with API token (scope=api)
"""
import asyncio
import httpx
from app.config import get_settings
from app.lean_client import LeanAPIClient
import json

PORTAL_ENTITY_ID = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"


async def test_all_data_endpoints():
    """Test all Data API endpoints with API token"""
    settings = get_settings()
    client = LeanAPIClient()

    print("=" * 80)
    print(f"🧪 Testing ALL Data API endpoints with API Token (scope=api)")
    print(f"   Entity ID: {PORTAL_ENTITY_ID}")
    print("=" * 80)

    try:
        # Get API token (scope=api, has data.read permission)
        api_token = await client.get_access_token()
        print(f"\n✅ API Token obtained (scope: api)")

        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as http_client:

            # Test 1: POST /data/v1/identity
            print("\n" + "=" * 80)
            print("Test 1: POST /data/v1/identity")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/identity",
                    json={"entity_id": PORTAL_ENTITY_ID},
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
                    print(f"   ❌ FAILED")
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 2: POST /data/v1/accounts
            print("\n" + "=" * 80)
            print("Test 2: POST /data/v1/accounts")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/accounts",
                    json={"entity_id": PORTAL_ENTITY_ID},
                    headers={
                        "Authorization": f"Bearer {api_token}",
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ SUCCESS!")
                    data = response.json()
                    accounts = data.get('payload', {}).get('accounts', [])
                    print(f"   Found {len(accounts)} accounts:")
                    for acc in accounts:
                        print(f"      - {acc.get('name')}: {acc.get('account_number')} ({acc.get('currency_code')})")
                else:
                    print(f"   ❌ FAILED")
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 3: POST /data/v1/balance (need to get account_id first)
            print("\n" + "=" * 80)
            print("Test 3: POST /data/v1/balance")
            print("=" * 80)
            try:
                # First get accounts to extract account_ids
                accounts_resp = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/accounts",
                    json={"entity_id": PORTAL_ENTITY_ID},
                    headers={
                        "Authorization": f"Bearer {api_token}",
                        "Content-Type": "application/json"
                    }
                )

                if accounts_resp.status_code == 200:
                    accounts = accounts_resp.json().get('payload', {}).get('accounts', [])
                    account_ids = [acc['account_id'] for acc in accounts]

                    print(f"   Testing balance for {len(account_ids)} accounts...")

                    response = await http_client.post(
                        f"{settings.lean_api_base_url}/data/v1/balance",
                        json={
                            "entity_id": PORTAL_ENTITY_ID,
                            "account_id": account_ids  # Pass array of account_ids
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
                        print(f"   ❌ FAILED")
                        print(f"   Response: {response.text}")
                else:
                    print(f"   ❌ Could not get accounts first")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 4: POST /data/v1/transactions (not GET)
            print("\n" + "=" * 80)
            print("Test 4: POST /data/v1/transactions")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/transactions",
                    json={"entity_id": PORTAL_ENTITY_ID},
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
                    for i, tx in enumerate(transactions[:5], 1):  # Show first 5
                        print(f"      {i}. {tx.get('description')}: {tx.get('amount')} {tx.get('currency_code')} ({tx.get('posted_date')})")
                    if len(transactions) > 5:
                        print(f"      ... and {len(transactions) - 5} more")
                else:
                    print(f"   ❌ FAILED")
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 5: GET /connect/v1/entities (list all entities)
            print("\n" + "=" * 80)
            print("Test 5: GET /connect/v1/entities (List all entities)")
            print("=" * 80)
            try:
                response = await http_client.get(
                    f"{settings.lean_api_base_url}/connect/v1/entities",
                    headers={
                        "Authorization": f"Bearer {api_token}",
                    }
                )
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ SUCCESS!")
                    data = response.json()
                    print(f"   Response: {json.dumps(data, indent=6)}")
                else:
                    print(f"   ❌ FAILED")
                    print(f"   Response: {response.text}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

        print("\n" + "=" * 80)
        print("✅ All tests completed!")
        print("=" * 80)

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(test_all_data_endpoints())
