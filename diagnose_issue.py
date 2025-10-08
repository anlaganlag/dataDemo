#!/usr/bin/env python3
"""诊断Customer和Bank连接状态"""

import asyncio
import httpx
from app.config import get_settings

async def diagnose():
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
        
        print("╔" + "═" * 68 + "╗")
        print("║" + " " * 20 + "诊断报告" + " " * 20 + "║")
        print("╚" + "═" * 68 + "╝")
        
        # Check 1: Customer exists
        print("\n📋 检查1: Customer是否存在?")
        print("─" * 70)
        customer_url = f"{settings.lean_api_base_url}/customers/{customer_id}"
        try:
            resp = await client.get(customer_url, headers=headers)
            if resp.status_code == 200:
                print(f"✅ Customer存在")
                print(f"   Customer ID: {customer_id}")
            else:
                print(f"❌ Customer不存在 (状态码: {resp.status_code})")
        except Exception as e:
            print(f"⚠️  检查失败: {e}")
        
        # Check 2: Bank connected
        print("\n🏦 检查2: 是否已连接银行?")
        print("─" * 70)
        accounts_url = f"{settings.lean_api_base_url}/data/v1/customers/{customer_id}/accounts"
        try:
            resp = await client.get(accounts_url, headers=headers)
            if resp.status_code == 200:
                data = resp.json()
                accounts = data.get("data", [])
                print(f"✅ 已连接银行,找到 {len(accounts)} 个账户")
                for acc in accounts[:3]:  # 只显示前3个
                    print(f"   - {acc.get('name')} ({acc.get('type')})")
            elif resp.status_code == 404:
                print(f"❌ 未连接银行")
                print(f"   错误: 404 Not Found")
                print(f"   URL: {accounts_url}")
            else:
                print(f"⚠️  其他错误 (状态码: {resp.status_code})")
                print(f"   响应: {resp.text[:200]}")
        except Exception as e:
            print(f"⚠️  检查失败: {e}")
        
        # Summary
        print("\n" + "═" * 70)
        print("📊 诊断结果")
        print("═" * 70)
        
        if resp.status_code == 404:
            print("\n🔍 问题定位:")
            print("   Customer已创建 ✅")
            print("   Bank未连接 ❌ ← 这是404错误的原因!")
            
            print("\n💡 解决方案:")
            print("   1. 访问 https://dev.leantech.me")
            print("   2. 找到 'Bank connections' 或 'Integration' → 'Test users'")
            print("   3. 点击 'Add test users' 按钮")
            print(f"   4. 为 Customer {customer_id} 连接银行")
            print("   5. 选择: Lean Mock Bank (LEAN_MB1_SAU)")
            print("   6. 使用测试凭证:")
            print("      Username: sanakemmer9923")
            print("      Password: zLJxcoBq")
            print("   7. 完成授权流程")
            print("\n   连接成功后,再次运行:")
            print(f'   curl "http://127.0.0.1:8000/api/accounts/{customer_id}"')
            
        elif resp.status_code == 200:
            print("\n✅ 所有检查通过!")
            print("   Customer已创建 ✅")
            print("   Bank已连接 ✅")
            print("   可以正常使用API了!")
            print(f'\n   测试命令:')
            print(f'   curl "http://127.0.0.1:8000/api/accounts/{customer_id}"')
            print(f'   curl "http://127.0.0.1:8000/api/transactions/{customer_id}"')
        
        print("\n" + "═" * 70)
        print("📖 详细说明请查看: UNDERSTANDING_LEAN.md")
        print("═" * 70 + "\n")

if __name__ == "__main__":
    asyncio.run(diagnose())
