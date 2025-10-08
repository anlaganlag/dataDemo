import asyncio
import httpx
from app.config import get_settings

async def test_token():
    settings = get_settings()

    # Test 1: General API token
    print("=" * 60)
    print("Test 1: General API scope token")
    print("=" * 60)

    payload = {
        "client_id": settings.lean_app_id,
        "client_secret": settings.lean_client_secret,
        "grant_type": "client_credentials",
        "scope": "api"
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{settings.lean_auth_url}/oauth2/token",
            data=payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )

        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Token obtained")
            print(f"   Expires in: {data.get('expires_in')}s")
            print(f"   Token (first 50 chars): {data['access_token'][:50]}...")
        else:
            print(f"❌ Error: {response.text}")

    # Test 2: Customer-scoped token
    print("\n" + "=" * 60)
    print("Test 2: Customer-scoped token")
    print("=" * 60)

    test_customer_id = "test-customer-123"
    payload["scope"] = f"customer.{test_customer_id}"

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{settings.lean_auth_url}/oauth2/token",
            data=payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )

        print(f"Scope: customer.{test_customer_id}")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Token obtained")
            print(f"   Expires in: {data.get('expires_in')}s")
            print(f"   Token (first 50 chars): {data['access_token'][:50]}...")

            # Decode JWT to check contents
            import base64
            import json
            token_parts = data['access_token'].split('.')
            if len(token_parts) >= 2:
                # Decode payload (add padding if needed)
                payload_b64 = token_parts[1]
                padding = 4 - (len(payload_b64) % 4)
                if padding != 4:
                    payload_b64 += '=' * padding

                payload_decoded = base64.urlsafe_b64decode(payload_b64)
                payload_json = json.loads(payload_decoded)

                print(f"\n   JWT Payload:")
                print(f"   - aud: {payload_json.get('aud')}")
                print(f"   - scope: {payload_json.get('scope')}")
                print(f"   - customers: {payload_json.get('customers')}")
        else:
            print(f"❌ Error: {response.text}")

if __name__ == "__main__":
    asyncio.run(test_token())
