#!/usr/bin/env python3
"""
检查Customer状态
"""
import asyncio
import httpx
from app.lean_client import LeanAPIClient
from app.config import get_settings


async def check_customer(customer_id: str):
    settings = get_settings()
    lean_client = LeanAPIClient()

    print(f"\n🔍 检查 Customer: {customer_id}")
    print("=" * 80)

    try:
        # 获取 Customer-scoped token
        token = await lean_client.get_access_token(customer_id=customer_id)
        print(f"✅ Token获取成功")

        # 尝试获取 Entities
        print(f"\n📊 查询 Entities...")
        async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
            response = await client.get(
                f"{settings.lean_api_base_url}/entities/v1",
                headers={"Authorization": f"Bearer {token}"}
            )

            print(f"   状态码: {response.status_code}")

            if response.status_code == 200:
                data = response.json()
                entities = data.get('data', [])

                if entities:
                    print(f"   ✅ 找到 {len(entities)} 个 Entity (银行已连接)")
                    for entity in entities:
                        print(f"\n   Entity ID: {entity.get('id')}")
                        print(f"   Bank: {entity.get('bank_identifier')}")
                        print(f"   Status: {entity.get('status')}")
                else:
                    print(f"   ⚠️  没有Entity (需要在Portal连接银行)")
                    print(f"\n   📝 下一步:")
                    print(f"   1. 访问 https://dev.leantech.me")
                    print(f"   2. 使用以下配置连接银行:")
                    print(f"      - App Token: {settings.lean_app_id}")
                    print(f"      - Customer ID: {customer_id}")
                    print(f"      - Sandbox: true")
                    print(f"   3. 选择 Lean Mock Bank")
                    print(f"   4. 登录: sanakemmer9923 / zLJxcoBq")

            elif response.status_code == 401:
                print(f"   ⚠️  401 未授权")
                print(f"   可能原因:")
                print(f"   - Customer ID不存在")
                print(f"   - Token权限不足")
                print(f"   响应: {response.text}")

            else:
                print(f"   ⚠️  响应: {response.text}")

    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()

    finally:
        await lean_client.close()

    print("\n" + "=" * 80)


if __name__ == "__main__":
    import sys

    # 可以通过命令行参数指定customer_id
    if len(sys.argv) > 1:
        customer_id = sys.argv[1]
    else:
        customer_id = "42a814c7-5923-44d4-9877-2b79a3352dc6"

    asyncio.run(check_customer(customer_id))
