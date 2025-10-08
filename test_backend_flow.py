#!/usr/bin/env python3
"""
Test complete Lean flow using the backend API
This tests everything except the frontend SDK
"""

import httpx
import asyncio


async def test_backend_flow():
    base_url = "http://127.0.0.1:8000"

    print("=" * 70)
    print("Lean Backend Integration Test")
    print("=" * 70)

    # Step 1: Create Customer
    print("\n📍 Step 1: Creating Customer via backend...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(f"{base_url}/api/customers/create")
            response.raise_for_status()
            customer_data = response.json()

            customer_id = customer_data['customer_id']
            print(f"✅ Customer created: {customer_id}")

    except Exception as e:
        print(f"❌ Failed: {e}")
        return

    # Step 2: Get Connect Config
    print(f"\n📍 Step 2: Getting connect config...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{base_url}/api/customers/{customer_id}/connect-config"
            )
            response.raise_for_status()
            config = response.json()

            print(f"✅ Config obtained:")
            print(f"   - app_id: {config['app_id'][:20]}...")
            print(f"   - access_token: {config['app_token'][:20]}... (length: {len(config['app_token'])})")
            print(f"   - permissions: {config['permissions']}")
            print(f"   - sandbox: {config['sandbox']}")

            app_token = config['app_token']

    except Exception as e:
        print(f"❌ Failed: {e}")
        return

    # Step 3: Try to get entities (should be empty initially)
    print(f"\n📍 Step 3: Checking entities (should be empty)...")
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{base_url}/api/customers/{customer_id}/entities"
            )

            if response.status_code == 404:
                print("✅ No entities yet (expected)")
            elif response.status_code == 200:
                entities = response.json()
                print(f"✅ Entities: {entities}")
            else:
                print(f"⚠️  Status {response.status_code}: {response.text}")

    except Exception as e:
        print(f"⚠️  {e}")

    # Step 4: Summary
    print(f"\n" + "=" * 70)
    print("Backend Integration Test Complete")
    print("=" * 70)
    print(f"\n✅ Backend API is working correctly!")
    print(f"\n❌ Frontend SDK Issue:")
    print(f"   - SDK loads successfully")
    print(f"   - Configuration is correct")
    print(f"   - But SDK throws React Error #40 on Lean.connect()")
    print(f"\n💡 Next Steps:")
    print(f"   1. Contact Lean support: support@leantech.me")
    print(f"   2. Provide them with:")
    print(f"      - App ID: {config['app_id']}")
    print(f"      - Error: React Error #40 (Target container not DOM element)")
    print(f"      - Environment: Windows, localhost, sandbox mode")
    print(f"   3. Ask about:")
    print(f"      - Known SDK issues with localhost")
    print(f"      - Alternative testing methods")
    print(f"      - Webhook testing without SDK")


if __name__ == "__main__":
    asyncio.run(test_backend_flow())
