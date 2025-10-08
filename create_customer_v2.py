import asyncio
import httpx
from app.config import get_settings

async def create_customer():
    """Create customer using correct Lean API endpoint"""
    settings = get_settings()
    
    async with httpx.AsyncClient() as client:
        # Step 1: Get token
        print("🔐 Getting access token...")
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
        
        token_data = token_response.json()
        access_token = token_data["access_token"]
        print(f"✅ Token: {access_token[:50]}...")
        
        # Step 2: Create customer using v1 endpoint
        print("\n📝 Creating customer...")
        customer_url = f"{settings.lean_api_base_url}/customers/v1"
        
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        customer_data = {
            "app_user_id": "test0"
        }
        
        response = await client.post(
            customer_url,
            json=customer_data,
            headers=headers
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code in [200, 201]:
            result = response.json()
            customer_id = result.get("customer_id")
            print(f"\n✅ SUCCESS! Customer created!")
            print(f"Customer ID: {customer_id}")
            print(f"App User ID: {result.get('app_user_id')}")
            print(f"\n🧪 Test with this command:")
            print(f'curl "http://127.0.0.1:8000/api/accounts/{customer_id}"')
            return customer_id
        else:
            print(f"\n❌ Failed to create customer")
            return None

if __name__ == "__main__":
    asyncio.run(create_customer())
