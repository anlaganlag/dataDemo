#!/usr/bin/env python3
"""
Test Lean API directly without SDK
Try to create a bank connection using API endpoints
"""

import httpx
import asyncio
from app.config import get_settings
from app.lean_client import LeanAPIClient


async def test_direct_connection():
    settings = get_settings()
    client = LeanAPIClient()

    print("=" * 70)
    print("Lean Sandbox Direct Connection Test")
    print("=" * 70)

    # Step 1: Create Customer
    print("\n📍 Step 1: Creating Customer...")
    try:
        token = await client.get_access_token()

        async with httpx.AsyncClient() as http_client:
            response = await http_client.post(
                f"{settings.lean_api_base_url}/customers/v1/users",
                headers={
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json"
                },
                json={
                    "app_user_id": f"test_user_{int(asyncio.get_event_loop().time())}"
                }
            )

            response.raise_for_status()
            customer = response.json()
            customer_id = customer['id']

            print(f"✅ Customer created: {customer_id}")

    except Exception as e:
        print(f"❌ Failed to create customer: {e}")
        return

    # Step 2: Get customer-scoped token
    print(f"\n📍 Step 2: Getting customer-scoped token...")
    try:
        customer_token = await client.get_access_token(customer_id=customer_id)
        print(f"✅ Token obtained (length: {len(customer_token)})")
    except Exception as e:
        print(f"❌ Failed to get token: {e}")
        return

    # Step 3: Get available banks in sandbox
    print(f"\n📍 Step 3: Getting available banks...")
    try:
        async with httpx.AsyncClient() as http_client:
            response = await http_client.get(
                f"{settings.lean_api_base_url}/data/v1/banks",
                headers={
                    "Authorization": f"Bearer {customer_token}"
                },
                params={
                    "country": "ae",
                    "sandbox": "true"
                }
            )

            response.raise_for_status()
            banks_data = response.json()
            banks = banks_data.get('data', [])

            print(f"✅ Found {len(banks)} banks")

            # Find Lean Mock Bank
            mock_bank = None
            for bank in banks:
                print(f"   - {bank.get('name')} (ID: {bank.get('id')})")
                if 'mock' in bank.get('name', '').lower():
                    mock_bank = bank

            if not mock_bank:
                print("⚠️  Lean Mock Bank not found, using first bank")
                mock_bank = banks[0] if banks else None

            if not mock_bank:
                print("❌ No banks available")
                return

            bank_id = mock_bank['id']
            print(f"\n   Selected: {mock_bank['name']} ({bank_id})")

    except Exception as e:
        print(f"❌ Failed to get banks: {e}")
        import traceback
        traceback.print_exc()
        return

    # Step 4: Create Entity (Bank Connection)
    print(f"\n📍 Step 4: Creating Entity (Bank Connection)...")
    print("   Note: In production, user would authenticate through SDK")
    print("   In sandbox, we might be able to create directly...")

    try:
        async with httpx.AsyncClient() as http_client:
            # Try to create entity
            response = await http_client.post(
                f"{settings.lean_api_base_url}/link/v1/entities",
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

            print(f"   Response status: {response.status_code}")
            print(f"   Response: {response.text[:500]}")

            if response.status_code == 200 or response.status_code == 201:
                entity = response.json()
                print(f"\n✅ Entity created: {entity.get('id')}")
                print(f"   Status: {entity.get('status')}")
                return entity
            else:
                print(f"\n⚠️  Status {response.status_code}: {response.text}")

    except Exception as e:
        print(f"❌ Failed to create entity: {e}")
        import traceback
        traceback.print_exc()

    # Alternative: Check if there's a sandbox-specific endpoint
    print(f"\n📍 Step 5: Checking sandbox-specific endpoints...")
    print("   Note: Entity creation typically requires user interaction via SDK")
    print("   Direct API creation is usually not supported (security reason)")

    print("\n" + "=" * 70)
    print("Test Complete")
    print("=" * 70)
    print("\n💡 Recommendations:")
    print("   1. Contact Lean support about SDK React Error #40")
    print("   2. Ask if there's a sandbox testing mode without SDK")
    print("   3. Request webhook testing endpoints")
    print("   4. Check if your app needs specific dashboard configuration")


if __name__ == "__main__":
    asyncio.run(test_direct_connection())
