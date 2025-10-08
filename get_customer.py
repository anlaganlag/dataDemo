import asyncio
import httpx
from app.config import get_settings

async def get_customer():
    """Get existing customer by app_user_id"""
    settings = get_settings()
    
    async with httpx.AsyncClient() as client:
        # Get token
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
        
        access_token = token_response.json()["access_token"]
        print(f"✅ Token obtained")
        
        # Get customer by app_user_id
        print("\n🔍 Getting customer info...")
        customer_url = f"{settings.lean_api_base_url}/customers/v1/app_user_id/test0"
        
        headers = {"Authorization": f"Bearer {access_token}"}
        
        response = await client.get(customer_url, headers=headers)
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            customer = response.json()
            customer_id = customer.get("customer_id")
            print(f"\n✅ Customer found!")
            print(f"Customer ID: {customer_id}")
            print(f"App User ID: {customer.get('app_user_id')}")
            print(f"\n🧪 Now test with:")
            print(f'curl "http://127.0.0.1:8000/api/accounts/{customer_id}"')
            return customer_id
        else:
            print(f"Response: {response.text}")

if __name__ == "__main__":
    asyncio.run(get_customer())
