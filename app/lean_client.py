import httpx
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import json
from app.config import get_settings


class LeanAPIClient:
    def __init__(self):
        self.settings = get_settings()
        self.access_token: Optional[str] = None
        self.token_expires_at: Optional[datetime] = None
        # trust_env=False to bypass system proxy settings that may cause connection issues
        self.client = httpx.AsyncClient(timeout=30.0, trust_env=False)
    
    async def get_access_token(self, customer_id: Optional[str] = None) -> str:
        """
        Get or refresh access token

        Args:
            customer_id: If provided, request customer-scoped token for SDK usage.
                        If None, request general API token.
        """
        # For customer-specific tokens, always request fresh token
        # For general tokens, check if cached token is still valid
        if not customer_id and self.access_token and self.token_expires_at:
            if datetime.utcnow() < self.token_expires_at - timedelta(minutes=5):
                return self.access_token

        # Request new token using client_credentials grant
        auth_url = f"{self.settings.lean_auth_url}/oauth2/token"

        # Use form data with client_id and client_secret (not Basic Auth)
        payload = {
            "client_id": self.settings.lean_app_id,
            "client_secret": self.settings.lean_client_secret,
            "grant_type": "client_credentials",
        }

        # Set scope based on whether customer_id is provided
        if customer_id:
            # Customer-specific scope for SDK usage
            payload["scope"] = f"customer.{customer_id}"
        else:
            # General API scope
            payload["scope"] = "api"

        response = await self.client.post(
            auth_url,
            data=payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )

        response.raise_for_status()
        token_data = response.json()

        access_token = token_data["access_token"]
        expires_in = token_data.get("expires_in", 3600)

        # Only cache general API token
        if not customer_id:
            self.access_token = access_token
            self.token_expires_at = datetime.utcnow() + timedelta(seconds=expires_in)

        print(f"✅ OAuth token obtained (scope: {payload['scope']}), expires in {expires_in}s")

        return access_token
    
    async def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict[Any, Any]:
        """Make authenticated request to Lean API"""
        token = await self.get_access_token()
        
        headers = kwargs.pop("headers", {})
        headers["Authorization"] = f"Bearer {token}"
        
        url = f"{self.settings.lean_api_base_url}{endpoint}"
        
        response = await self.client.request(
            method,
            url,
            headers=headers,
            **kwargs
        )
        
        response.raise_for_status()
        return response.json()
    
    async def get_customer(self, customer_id: str) -> Dict[Any, Any]:
        """Get customer details"""
        return await self._make_request("GET", f"/customers/{customer_id}")
    
    async def get_accounts(self, customer_id: str) -> Dict[Any, Any]:
        """Get customer accounts"""
        return await self._make_request("GET", f"/data/v1/customers/{customer_id}/accounts")
    
    async def get_transactions(
        self, 
        customer_id: str,
        account_id: Optional[str] = None,
        from_date: Optional[str] = None,
        to_date: Optional[str] = None
    ) -> Dict[Any, Any]:
        """Get transactions for a customer or specific account"""
        params = {}
        if account_id:
            params["account_id"] = account_id
        if from_date:
            params["from"] = from_date
        if to_date:
            params["to"] = to_date
        
        return await self._make_request(
            "GET",
            f"/data/v1/customers/{customer_id}/transactions",
            params=params
        )
    
    async def get_balance(self, customer_id: str, account_id: str) -> Dict[Any, Any]:
        """Get account balance"""
        return await self._make_request(
            "GET",
            f"/data/v1/customers/{customer_id}/accounts/{account_id}/balance"
        )
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()
