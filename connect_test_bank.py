"""
使用Lean提供的测试用户连接Mock Bank

测试用户凭证 (从截图):
- Username: sanakemmer9923, Password: zLJxcoBq
- Username: jordanchamplin2609, Password: qyCZWvtVJpo  
- Username: mandakulas5114, Password: qiVOrCCsjZoN1le
等等...
"""

import asyncio
import httpx
from app.config import get_settings

async def create_entity_for_bank_connection():
    """Create an entity (e.g., payment intent) to trigger Lean Connect flow"""
    settings = get_settings()
    customer_id = "46340375-ec7b-46c3-a5b3-e7be51804358"
    
    async with httpx.AsyncClient() as client:
        # Get token
        auth_url = f"{settings.lean_auth_url}/oauth2/token"
        token_payload = {
            "client_id": settings.lean_app_id,
            "client_secret": settings.lean_client_secret,
            "grant_type": "client_credentials",
            "scope": "api"
        }
        token_response = await client.post(
            auth_url,
            data=token_payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        
        access_token = token_response.json()["access_token"]
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        print("=" * 70)
        print("🏦 LEAN MOCK BANK - TEST USER SETUP")
        print("=" * 70)
        
        # Try to create a connect session/entity
        print(f"\n📋 Customer ID: {customer_id}")
        print("\n🔗 To connect a test bank, you need to:")
        print("\n1. Create a Lean Connect session via API or Portal")
        print("2. Use one of the test users provided:")
        print("\n   Test User Examples:")
        print("   ├─ Username: sanakemmer9923")
        print("   │  Password: zLJxcoBq")
        print("   │")
        print("   ├─ Username: jordanchamplin2609")
        print("   │  Password: qyCZWvtVJpo")
        print("   │")
        print("   └─ Username: mandakulas5114")
        print("      Password: qiVOrCCsjZoN1le")
        
        # Try to create an entity (this might require specific permissions)
        print("\n" + "=" * 70)
        print("🔍 Attempting to create connect session...")
        print("=" * 70)
        
        # Method 1: Try creating a connect session
        connect_url = f"{settings.lean_api_base_url}/link/v1/connect"
        
        connect_data = {
            "customer_id": customer_id,
            "permissions": ["accounts", "identity", "transactions", "balance"],
            "bank_identifier": "LEAN_MB1_SAU"  # Lean Mock Bank
        }
        
        response = await client.post(
            connect_url,
            json=connect_data,
            headers=headers
        )
        
        print(f"\nStatus: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        
        if response.status_code in [200, 201]:
            result = response.json()
            connect_url = result.get("link_url") or result.get("url")
            print(f"\n✅ Connect session created!")
            print(f"🔗 Open this URL to connect bank:")
            print(f"   {connect_url}")
            print(f"\n   Use test credentials from the list above")
        else:
            print("\n" + "=" * 70)
            print("💡 ALTERNATIVE: Use Developer Portal UI")
            print("=" * 70)
            print("\n1. Go to: https://dev.leantech.me")
            print("2. Navigate to: Bank connections > Add connection")
            print(f"3. Select customer: {customer_id}")
            print("4. Choose: Lean Mock Bank (LEAN_MB1_SAU)")
            print("5. Use test credentials:")
            print("   Username: sanakemmer9923")
            print("   Password: zLJxcoBq")
            print("\n6. Complete the connection flow")
            print("\n7. Then test:")
            print(f'   curl "http://127.0.0.1:8000/api/accounts/{customer_id}"')

if __name__ == "__main__":
    asyncio.run(create_entity_for_bank_connection())
