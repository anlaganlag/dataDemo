#!/usr/bin/env python3
"""
使用Lean Data API创建Entity - 连接银行账户
官方文档: https://docs.leantech.me/docs/creating-a-bank-connection
"""

import asyncio
import httpx
import json
from app.config import get_settings

async def create_entity():
    """创建Entity来建立银行连接"""
    settings = get_settings()
    customer_id = "46340375-ec7b-46c3-a5b3-e7be51804358"
    
    print("=" * 70)
    print("🏦 创建Entity - 连接Bank到Customer")
    print("=" * 70)
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        # Step 1: 获取Access Token
        print("\n📝 步骤 1/3: 获取Access Token...")
        print("-" * 70)
        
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
        
        if token_response.status_code != 200:
            print(f"❌ 获取Token失败: {token_response.text}")
            return
        
        access_token = token_response.json()["access_token"]
        print(f"✅ Token获取成功")
        
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        # Step 2: 创建Entity
        print("\n🔗 步骤 2/3: 创建Entity...")
        print("-" * 70)
        
        entity_url = f"{settings.lean_api_base_url}/data/v1/entities"
        
        entity_data = {
            "customer_id": customer_id,
            "bank_identifier": "LEAN_MB1_SAU",  # Lean Mock Bank - Saudi
            "type": "ACCOUNT"
        }
        
        print(f"请求URL: {entity_url}")
        print(f"请求数据: {json.dumps(entity_data, indent=2)}")
        
        response = await client.post(
            entity_url,
            json=entity_data,
            headers=headers
        )
        
        print(f"\n响应状态: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        # Step 3: 处理响应
        print("\n" + "=" * 70)
        
        if response.status_code in [200, 201]:
            result = response.json()
            entity_id = result.get("entity_id") or result.get("id")
            
            print("✅ Entity创建成功!")
            print(f"Entity ID: {entity_id}")
            print(f"\n响应详情:")
            print(json.dumps(result, indent=2))
            
            # 可能返回一个link_url用于完成授权
            if "link_url" in result or "url" in result:
                link = result.get("link_url") or result.get("url")
                print(f"\n🔗 需要完成授权,打开此链接:")
                print(f"   {link}")
                print(f"\n   使用测试凭证:")
                print(f"   Username: sanakemmer9923")
                print(f"   Password: zLJxcoBq")
            
        elif response.status_code == 400:
            print("❌ 请求参数错误")
            print(f"   错误详情: {response.text}")
            
        elif response.status_code == 404:
            print("❌ API端点不存在")
            print(f"   可能的原因:")
            print(f"   1. 端点URL不正确")
            print(f"   2. API版本不匹配")
            print(f"   3. 需要使用不同的端点")
            
            # 尝试其他可能的端点
            print("\n🔄 尝试其他端点...")
            
            # 尝试1: 不带版本号
            alt_url1 = f"{settings.lean_api_base_url}/entities"
            print(f"\n尝试: {alt_url1}")
            resp1 = await client.post(alt_url1, json=entity_data, headers=headers)
            print(f"状态: {resp1.status_code} - {resp1.text[:200]}")
            
            # 尝试2: v2版本
            alt_url2 = f"{settings.lean_api_base_url}/data/v2/entities"
            print(f"\n尝试: {alt_url2}")
            resp2 = await client.post(alt_url2, json=entity_data, headers=headers)
            print(f"状态: {resp2.status_code} - {resp2.text[:200]}")
            
        elif response.status_code == 403:
            print("❌ 权限不足")
            print(f"   当前Token的scope可能不包含创建Entity的权限")
            print(f"   需要的权限: entity.write 或 data.write")
            
        else:
            print(f"⚠️  未预期的响应")
            print(f"   状态码: {response.status_code}")
            print(f"   内容: {response.text}")
        
        # Step 4: 验证连接
        print("\n" + "=" * 70)
        print("🧪 步骤 3/3: 验证Bank Connection...")
        print("-" * 70)
        
        accounts_url = f"{settings.lean_api_base_url}/data/v1/customers/{customer_id}/accounts"
        acc_response = await client.get(accounts_url, headers=headers)
        
        if acc_response.status_code == 200:
            print("✅ Bank连接成功!")
            accounts = acc_response.json()
            print(f"找到 {len(accounts.get('data', []))} 个账户")
            print(f"\n现在可以测试:")
            print(f'curl "http://127.0.0.1:8000/api/accounts/{customer_id}"')
        else:
            print("⚠️  Bank连接可能还未完成")
            print(f"状态: {acc_response.status_code}")
            
            if response.status_code in [200, 201]:
                print(f"\n💡 如果Entity创建成功但还没有accounts:")
                print(f"   1. Entity可能需要时间初始化")
                print(f"   2. 可能需要用户完成授权流程 (检查是否有link_url)")
                print(f"   3. 等待几秒后再次测试")
        
        print("\n" + "=" * 70)

if __name__ == "__main__":
    asyncio.run(create_entity())
