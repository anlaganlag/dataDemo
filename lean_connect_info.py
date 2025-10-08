import asyncio
import httpx
from app.config import get_settings

async def check_customer_status():
    """Check customer and provide Lean Connect instructions"""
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
        headers = {"Authorization": f"Bearer {access_token}"}
        
        # Check customer
        print("=" * 60)
        print("📊 CUSTOMER STATUS CHECK")
        print("=" * 60)
        
        customer_url = f"{settings.lean_api_base_url}/customers/{customer_id}"
        response = await client.get(customer_url, headers=headers)
        
        print(f"\n1️⃣ Customer exists: {response.status_code == 200}")
        if response.status_code == 200:
            print(f"   Customer ID: {customer_id}")
        
        # Check accounts
        accounts_url = f"{settings.lean_api_base_url}/data/v1/customers/{customer_id}/accounts"
        acc_response = await client.get(accounts_url, headers=headers)
        
        print(f"\n2️⃣ Accounts connected: {acc_response.status_code == 200}")
        
        if acc_response.status_code == 404:
            print("   ⚠️  No bank accounts connected yet")
            print("\n" + "=" * 60)
            print("📝 NEXT STEPS - Connect a Bank Account:")
            print("=" * 60)
            print("\nTo get data, you need to connect a bank account using Lean Connect:")
            print("\nOption 1: Use Lean Connect SDK (Web)")
            print("-" * 60)
            print("1. Go to https://dev.leantech.me")
            print("2. Navigate to 'Lean Connect' section")
            print("3. Generate a Lean Connect link for this customer:")
            print(f"   Customer ID: {customer_id}")
            print("4. Open the link and connect a test bank")
            print("5. Lean provides sandbox test banks for testing")
            
            print("\nOption 2: Create Entity (Payment Intent)")
            print("-" * 60)
            print("Create a payment intent or entity that triggers bank connection")
            
            print("\nOption 3: Check Documentation")
            print("-" * 60)
            print("See 'Lean Data Guide' from your email (password: j7sg6hk9)")
            print("It should have instructions on sandbox bank connection")
            
            print("\n" + "=" * 60)
            print("💡 Once bank is connected, test with:")
            print("=" * 60)
            print(f'curl "http://127.0.0.1:8000/api/accounts/{customer_id}"')
            print(f'curl "http://127.0.0.1:8000/api/transactions/{customer_id}"')
        
        elif acc_response.status_code == 200:
            accounts = acc_response.json()
            print(f"   ✅ Found {len(accounts.get('data', []))} accounts")
            print("\n🎉 Ready to test transactions!")
            print(f'curl "http://127.0.0.1:8000/api/transactions/{customer_id}"')

if __name__ == "__main__":
    asyncio.run(check_customer_status())
