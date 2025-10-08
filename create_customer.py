import asyncio
import httpx
from app.config import get_settings

async def create_test_customer():
    """Create a test customer in Lean sandbox"""
    settings = get_settings()
    
    # Get access token
    auth_url = f"{settings.lean_auth_url}/oauth2/token"
    
    async with httpx.AsyncClient() as client:
        # Step 1: Get token
        print("🔐 Getting access token...")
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
        
        if token_response.status_code != 200:
            print(f"❌ Auth failed: {token_response.text}")
            return
        
        token_data = token_response.json()
        access_token = token_data["access_token"]
        print(f"✅ Token obtained")
        
        # Step 2: Create a customer
        print("\n📝 Creating test customer...")
        customer_url = f"{settings.lean_api_base_url}/customers"
        
        customer_data = {
            "app_user_id": "test_user_20251006",
            "reference_id": "ref_test_20251006"
        }
        
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        customer_response = await client.post(
            customer_url,
            json=customer_data,
            headers=headers
        )
        
        print(f"Response status: {customer_response.status_code}")
        print(f"Response: {customer_response.text}")
        
        if customer_response.status_code in [200, 201]:
            customer_result = customer_response.json()
            customer_id = customer_result.get("customer_id")
            print(f"\n✅ Customer created successfully!")
            print(f"Customer ID: {customer_id}")
            print(f"\nTest with:")
            print(f"curl http://127.0.0.1:8000/api/accounts/{customer_id}")
        else:
            print(f"\n⚠️  Could not create customer")
            print("This might be normal - you may need to:")
            print("1. Go to https://dev.leantech.me")
            print("2. Create a customer through the UI")
            print("3. Or check the API documentation for customer creation")

if __name__ == "__main__":
    asyncio.run(create_test_customer())
