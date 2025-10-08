#!/usr/bin/env python3
"""
基于Portal文档的正确Lean集成流程
"""
import asyncio
import httpx


APP_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
AUTH_URL = "https://auth.sandbox.leantech.me"
API_URL = "https://sandbox.leantech.me"


async def main():
    print("=" * 80)
    print("🎯 Lean正确集成流程 - 基于Portal文档")
    print("=" * 80)

    # 步骤1: 获取API Access Token
    print("\n📍 步骤 1: 获取API Access Token (scope=api)")
    print("-" * 80)

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{AUTH_URL}/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": APP_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": "api"
            }
        )

        if response.status_code == 200:
            token_data = response.json()
            api_token = token_data["access_token"]
            print(f"✅ API Token获取成功")
            print(f"   Expires in: {token_data['expires_in']}秒")
        else:
            print(f"❌ 失败: {response.status_code} - {response.text}")
            return

    # 步骤2: 创建Customer
    print("\n📍 步骤 2: 创建Customer")
    print("-" * 80)

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{API_URL}/customers/v1",
            headers={
                "Authorization": f"Bearer {api_token}",
                "Content-Type": "application/json"
            },
            json={"app_user_id": f"portal_test_{int(__import__('time').time())}"}
        )

        if response.status_code in [200, 201]:
            customer = response.json()
            customer_id = customer.get("customer_id") or customer.get("id")
            app_user_id = customer.get("app_user_id")
            print(f"✅ Customer创建成功")
            print(f"   Customer ID: {customer_id}")
            print(f"   App User ID: {app_user_id}")
        else:
            print(f"❌ 失败: {response.status_code} - {response.text}")
            return

    # 步骤3: 获取Customer Access Token
    print(f"\n📍 步骤 3: 获取Customer Access Token")
    print("-" * 80)

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            f"{AUTH_URL}/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": APP_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": f"customer.{customer_id}"
            }
        )

        if response.status_code == 200:
            token_data = response.json()
            customer_token = token_data["access_token"]
            print(f"✅ Customer Token获取成功")
            print(f"   Scope: {token_data['scope']}")
            print(f"   Expires in: {token_data['expires_in']}秒")
        else:
            print(f"❌ 失败: {response.status_code} - {response.text}")
            return

    # 步骤4: 生成Lean.connect()配置
    print(f"\n📍 步骤 4: 生成Lean.connect()配置")
    print("-" * 80)

    connect_config = f'''
Lean.connect({{
  app_token: '{APP_ID}',
  access_token: '{customer_token}',
  customer_id: '{customer_id}',
  permissions: ["identity", "accounts", "transactions", "balance"],
  sandbox: true,
  callback: function(response) {{
    console.log('✅ 回调:', response);
    if (response.status === 'SUCCESS') {{
      console.log('🎉 Entity ID:', response.entity_id);
      alert('成功! Entity ID: ' + response.entity_id);
    }}
  }},
  exit: function(response) {{
    console.log('退出:', response);
  }}
}})
'''

    print("✅ 配置生成成功")
    print("\n" + "=" * 80)
    print("📋 在Portal执行以下代码:")
    print("=" * 80)
    print(connect_config)
    print("=" * 80)

    # 保存到文件
    with open("lean_connect_config_correct.txt", "w", encoding="utf-8") as f:
        f.write(f"""// Lean.connect() 正确配置
// 生成时间: {__import__('datetime').datetime.now()}
// Customer ID: {customer_id}
// Token有效期: 3599秒

{connect_config}

// ========================================
// 使用步骤:
// ========================================
// 1. 访问 https://dev.leantech.me
// 2. 按 F12 打开开发者控制台
// 3. 切换到 Console 标签
// 4. 复制上面的代码粘贴到控制台并回车
// 5. 选择 Lean Mock Bank
// 6. 登录:
//    Username: sanakemmer9923
//    Password: zLJxcoBq
// 7. 完成授权
// 8. 获取Entity ID
// ========================================

// ⚠️  关键发现:
// app_token: App ID (不是JWT token!)
// access_token: Customer-scoped JWT token
// 需要同时提供两个参数！
// ========================================
""")

    print(f"\n✅ 配置已保存到: lean_connect_config_correct.txt")

    print("\n" + "=" * 80)
    print("📊 下一步操作")
    print("=" * 80)
    print("""
1. 在Portal控制台执行上面的Lean.connect()代码
2. 选择 Lean Mock Bank 并登录
3. 完成授权后获得Entity ID
4. 使用Entity ID测试数据API

提示: Token有效期1小时，如过期需重新运行此脚本
""")
    print("=" * 80)


if __name__ == "__main__":
    asyncio.run(main())
