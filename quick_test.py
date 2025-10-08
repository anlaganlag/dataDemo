import httpx
import asyncio
from app.lean_client import LeanAPIClient

async def quick_test():
    customer_id = "343591a0-1525-4ff5-bc0c-75e0f95186aa"
    
    client = LeanAPIClient()
    
    # Get customer-scoped token
    try:
        token = await client.get_access_token(customer_id=customer_id)
        print(f"✅ Token obtained")
        
        # Try to get customer info
        async with httpx.AsyncClient() as http:
            # Try different endpoints
            endpoints = [
                f"https://sandbox.leantech.me/customers/v1/customers/{customer_id}",
                f"https://sandbox.leantech.me/data/v1/customers/{customer_id}",
            ]
            
            for url in endpoints:
                try:
                    resp = await http.get(url, headers={"Authorization": f"Bearer {token}"})
                    print(f"\n{url}")
                    print(f"Status: {resp.status_code}")
                    if resp.status_code == 200:
                        print(f"Response: {resp.json()}")
                except Exception as e:
                    print(f"Error: {e}")
                    
    except Exception as e:
        print(f"❌ Error: {e}")

asyncio.run(quick_test())
