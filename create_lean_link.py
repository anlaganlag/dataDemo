#!/usr/bin/env python3
"""
使用Lean Connect API创建银行连接链接
这是官方推荐的方式
"""

import asyncio
import httpx
import json
from app.config import get_settings

async def create_lean_connect_link():
    """创建Lean Connect链接"""
    settings = get_settings()
    customer_id = "46340375-ec7b-46c3-a5b3-e7be51804358"
    
    print("=" * 70)
    print("🔗 创建Lean Connect Link - 连接银行")
    print("=" * 70)
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        # 获取Token
        print("\n📝 获取Access Token...")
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
        print(f"✅ Token获取成功")
        
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        # 尝试不同的Connect端点
        endpoints = [
            ("/link/v1", {
                "customer_id": customer_id,
                "permissions": ["accounts", "identity", "transactions", "balance"],
                "bank_identifier": "LEAN_MB1_SAU"
            }),
            ("/connect/v1", {
                "customer_id": customer_id,
                "permissions": ["accounts", "identity", "transactions", "balance"],
                "bank_identifier": "LEAN_MB1_SAU"
            }),
            ("/link/v1/connect", {
                "customer_id": customer_id,
                "permissions": ["accounts", "identity", "transactions", "balance"],
                "bank_identifier": "LEAN_MB1_SAU"
            })
        ]
        
        for endpoint, data in endpoints:
            url = f"{settings.lean_api_base_url}{endpoint}"
            print(f"\n🔄 尝试端点: {url}")
            print(f"数据: {json.dumps(data, indent=2)}")
            
            response = await client.post(url, json=data, headers=headers)
            print(f"状态: {response.status_code}")
            print(f"响应: {response.text[:300]}")
            
            if response.status_code in [200, 201]:
                result = response.json()
                print(f"\n✅ 成功!")
                print(json.dumps(result, indent=2))
                
                link_url = result.get("link_url") or result.get("url") or result.get("connect_url")
                if link_url:
                    print(f"\n🎉 Lean Connect链接创建成功!")
                    print(f"🔗 打开此链接完成银行连接:")
                    print(f"   {link_url}")
                    print(f"\n   使用测试凭证:")
                    print(f"   Username: sanakemmer9923")
                    print(f"   Password: zLJxcoBq")
                    return
        
        print("\n" + "=" * 70)
        print("❌ 所有Connect API端点都不可用")
        print("=" * 70)
        print("\n💡 这表明你的账户可能需要:")
        print("   1. 特殊权限或配置")
        print("   2. 使用Developer Portal UI方式")
        print("   3. 联系Lean支持团队获取正确的API端点")
        
        print("\n" + "=" * 70)
        print("📋 推荐方案: 使用Developer Portal")
        print("=" * 70)
        print(f"""
1. 访问: https://dev.leantech.me
2. 登录账户
3. 找到: Integration → Test users 页面
4. 点击: "Add test users" 按钮
5. 配置:
   Customer ID: {customer_id}
   Bank: Lean Mock Bank (LEAN_MB1_SAU)
6. 使用测试凭证:
   Username: sanakemmer9923
   Password: zLJxcoBq
7. 完成授权流程

这是最可靠且Lean官方推荐的测试方式!
        """)

if __name__ == "__main__":
    asyncio.run(create_lean_connect_link())
