"""
Test Data API using the exact Customer and Entity IDs that succeeded in Portal
Customer: 42a814c7-5923-44d4-9877-2b79a3352dc6
Entity: d9d3687d-bdfc-4cda-b0ce-c9226158e42a
"""
import asyncio
import httpx
from app.config import get_settings
from app.lean_client import LeanAPIClient
import json
import base64

# Portal's successful IDs
PORTAL_CUSTOMER_ID = "42a814c7-5923-44d4-9877-2b79a3352dc6"
PORTAL_ENTITY_ID = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"


def decode_token(token: str):
    """Decode JWT to inspect payload"""
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None

        # Add padding if needed
        payload = parts[1]
        padding = 4 - len(payload) % 4
        if padding != 4:
            payload += '=' * padding

        decoded = base64.urlsafe_b64decode(payload)
        return json.loads(decoded)
    except Exception as e:
        return f"Error: {e}"


async def test_all_methods():
    """Test Data API with multiple authentication approaches"""
    settings = get_settings()
    client = LeanAPIClient()

    print("=" * 80)
    print(f"🧪 Testing with Portal's successful IDs:")
    print(f"   Customer: {PORTAL_CUSTOMER_ID}")
    print(f"   Entity: {PORTAL_ENTITY_ID}")
    print("=" * 80)

    try:
        # Get both token types
        api_token = await client.get_access_token()
        customer_token = await client.get_access_token(customer_id=PORTAL_CUSTOMER_ID)

        print("\n📋 Token Analysis:")
        print(f"   API Token Payload: {json.dumps(decode_token(api_token), indent=6)}")
        print(f"   Customer Token Payload: {json.dumps(decode_token(customer_token), indent=6)}")

        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as http_client:

            # Test 1: POST /data/v1/accounts with Bearer token (Customer-scoped)
            print("\n" + "=" * 80)
            print("Test 1: POST /data/v1/accounts (Bearer Customer Token)")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/accounts",
                    json={"entity_id": PORTAL_ENTITY_ID},
                    headers={
                        "Authorization": f"Bearer {customer_token}",
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 2: POST /data/v1/accounts with Bearer token (API-scoped)
            print("\n" + "=" * 80)
            print("Test 2: POST /data/v1/accounts (Bearer API Token)")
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
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 3: POST /data/v1/accounts with lean-app-token header (App ID)
            print("\n" + "=" * 80)
            print("Test 3: POST /data/v1/accounts (lean-app-token: App ID)")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/accounts",
                    json={"entity_id": PORTAL_ENTITY_ID},
                    headers={
                        "lean-app-token": settings.lean_app_id,
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 4: POST /data/v1/accounts with BOTH headers
            print("\n" + "=" * 80)
            print("Test 4: POST /data/v1/accounts (BOTH Bearer + lean-app-token)")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/accounts",
                    json={"entity_id": PORTAL_ENTITY_ID},
                    headers={
                        "Authorization": f"Bearer {customer_token}",
                        "lean-app-token": settings.lean_app_id,
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 5: POST /data/v1/identity with BOTH headers
            print("\n" + "=" * 80)
            print("Test 5: POST /data/v1/identity (BOTH Bearer + lean-app-token)")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/identity",
                    json={"entity_id": PORTAL_ENTITY_ID},
                    headers={
                        "Authorization": f"Bearer {customer_token}",
                        "lean-app-token": settings.lean_app_id,
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 6: POST /data/v1/balance with BOTH headers
            print("\n" + "=" * 80)
            print("Test 6: POST /data/v1/balance (BOTH Bearer + lean-app-token)")
            print("=" * 80)
            try:
                response = await http_client.post(
                    f"{settings.lean_api_base_url}/data/v1/balance",
                    json={"entity_id": PORTAL_ENTITY_ID},
                    headers={
                        "Authorization": f"Bearer {customer_token}",
                        "lean-app-token": settings.lean_app_id,
                        "Content-Type": "application/json"
                    }
                )
                print(f"   Status: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 7: GET /entities/v1/{entity_id}
            print("\n" + "=" * 80)
            print("Test 7: GET /entities/v1/{entity_id} (Bearer Customer Token)")
            print("=" * 80)
            try:
                response = await http_client.get(
                    f"{settings.lean_api_base_url}/entities/v1/{PORTAL_ENTITY_ID}",
                    headers={
                        "Authorization": f"Bearer {customer_token}",
                    }
                )
                print(f"   Status: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

            # Test 8: GET /entities/v1/{entity_id} with API token
            print("\n" + "=" * 80)
            print("Test 8: GET /entities/v1/{entity_id} (Bearer API Token)")
            print("=" * 80)
            try:
                response = await http_client.get(
                    f"{settings.lean_api_base_url}/entities/v1/{PORTAL_ENTITY_ID}",
                    headers={
                        "Authorization": f"Bearer {api_token}",
                    }
                )
                print(f"   Status: {response.status_code}")
                print(f"   Response: {response.text[:500]}")
            except Exception as e:
                print(f"   ❌ Error: {e}")

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(test_all_methods())
