"""
Lean Bank Connection Module
基于官方文档: https://docs.leantech.me/docs/creating-a-bank-connection
"""
from typing import Optional, Dict, Any
from app.lean_client import LeanAPIClient
from app.config import get_settings


class LeanBankConnector:
    """处理Lean银行连接逻辑"""
    
    def __init__(self):
        self.settings = get_settings()
        self.client = LeanAPIClient()
    
    async def create_customer(self, app_user_id: Optional[str] = None) -> Dict[str, Any]:
        """
        创建Lean Customer
        
        Args:
            app_user_id: 可选的应用用户ID
            
        Returns:
            包含customer_id的字典
        """
        import httpx
        import uuid
        
        token = await self.client.get_access_token()
        
        # 生成唯一的app_user_id
        if not app_user_id:
            app_user_id = f"user_{uuid.uuid4().hex[:8]}"
        
        payload = {
            "app_user_id": app_user_id
        }
        
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as http_client:
            response = await http_client.post(
                f"{self.settings.lean_api_base_url}/customers/v1",
                json=payload,
                headers={
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json"
                }
            )
            
            response.raise_for_status()
            result = response.json()
            
            return {
                "customer_id": result.get("customer_id"),
                "app_user_id": result.get("app_user_id"),
                "created_at": result.get("created_at")
            }
    
    async def get_entity(self, entity_id: str) -> Dict[str, Any]:
        """
        获取Entity详情
        
        Args:
            entity_id: Entity ID
            
        Returns:
            Entity对象详情
        """
        return await self.client._make_request(
            "GET",
            f"/data/v1/entities/{entity_id}"
        )
    
    async def get_customer_entities(self, customer_id: str) -> Dict[str, Any]:
        """
        获取Customer的所有Entity（银行连接）
        
        Args:
            customer_id: Customer ID
            
        Returns:
            Entity列表
        """
        return await self.client._make_request(
            "GET",
            f"/data/v1/customers/{customer_id}/entities"
        )
    
    async def delete_entity(self, entity_id: str) -> Dict[str, Any]:
        """
        删除Entity（断开银行连接）
        
        Args:
            entity_id: Entity ID
            
        Returns:
            删除结果
        """
        return await self.client._make_request(
            "DELETE",
            f"/data/v1/entities/{entity_id}"
        )
    
    def get_connect_config(
        self, 
        customer_id: str,
        permissions: Optional[list] = None,
        sandbox: bool = True
    ) -> Dict[str, Any]:
        """
        生成Lean Connect配置
        用于前端LinkSDK
        
        Args:
            customer_id: Customer ID
            permissions: 权限列表，默认为UAE推荐的权限
            sandbox: 是否使用沙盒模式
            
        Returns:
            LinkSDK配置字典
        """
        if permissions is None:
            # UAE推荐的权限（根据官方文档）
            permissions = ["identity", "accounts", "balance", "transactions"]
        
        return {
            "customer_id": customer_id,
            "permissions": permissions,
            "sandbox": sandbox,
            "success_redirect_url": None,  # 可选
            "fail_redirect_url": None,      # 可选
        }
    
    async def close(self):
        """关闭客户端连接"""
        await self.client.close()

