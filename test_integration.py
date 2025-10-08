import asyncio
import httpx
from app.lean_client import LeanAPIClient
from app.config import get_settings


async def test_authentication():
    """Test OAuth token authentication"""
    print("\n🔐 Testing Authentication...")
    client = LeanAPIClient()
    
    try:
        token = await client.get_access_token()
        print(f"✅ Access Token obtained: {token[:50]}...")
        print(f"✅ Token expires at: {client.token_expires_at}")
        return True
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return False
    finally:
        await client.close()


async def test_api_endpoints():
    """Test basic API endpoints"""
    print("\n📡 Testing API Endpoints...")
    
    settings = get_settings()
    
    # Test with a sample customer ID (you'll need to replace this with a real one)
    # For sandbox testing, you might need to create a test customer first
    
    async with httpx.AsyncClient() as http_client:
        # Test authentication endpoint directly
        auth_url = f"{settings.lean_auth_url}/oauth2/token"
        
        payload = {
            "client_id": settings.lean_app_id,
            "client_secret": settings.lean_client_secret,
            "grant_type": "client_credentials",
            "scope": "api"
        }
        response = await http_client.post(
            auth_url,
            data=payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        
        if response.status_code == 200:
            print("✅ OAuth token endpoint working")
            token_data = response.json()
            print(f"   Token type: {token_data.get('token_type')}")
            print(f"   Expires in: {token_data.get('expires_in')} seconds")
            print(f"   Scopes: {token_data.get('scope')}")
        else:
            print(f"❌ OAuth failed: {response.status_code} - {response.text}")


async def test_local_api():
    """Test local FastAPI endpoints"""
    print("\n🚀 Testing Local FastAPI Server...")
    print("   Start server with: uvicorn app.main:app --reload")
    print("   Then access:")
    print("   - http://localhost:8000/docs (Swagger UI)")
    print("   - http://localhost:8000/redoc (ReDoc)")
    print("\n   Available endpoints:")
    print("   - GET  /api/accounts/{customer_id}")
    print("   - GET  /api/transactions/{customer_id}")
    print("   - GET  /api/balance/{customer_id}/{account_id}")
    print("   - POST /api/webhooks/lean")
    print("   - GET  /api/db/transactions")


async def main():
    print("=" * 60)
    print("🧪 LEAN API INTEGRATION TEST SUITE")
    print("=" * 60)
    
    # Test 1: Authentication
    auth_success = await test_authentication()
    
    # Test 2: API Endpoints
    await test_api_endpoints()
    
    # Test 3: Local API info
    await test_local_api()
    
    print("\n" + "=" * 60)
    if auth_success:
        print("✅ BASIC TESTS PASSED")
        print("\n📋 Next Steps:")
        print("1. Run: pip install -r requirements.txt")
        print("2. Start API: uvicorn app.main:app --reload")
        print("3. Visit: http://localhost:8000/docs")
        print("4. Create a test customer in Lean portal")
        print("5. Test endpoints with real customer_id")
    else:
        print("⚠️  AUTHENTICATION FAILED - Check your credentials")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
