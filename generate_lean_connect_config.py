#!/usr/bin/env python3
"""
生成Lean.connect所需的配置
"""
import asyncio
import httpx

APP_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
CUSTOMER_ID = "1681c34c-a895-41af-9110-e24b278fd659"

async def generate_config():
    print("=" * 80)
    print("生成 Lean.connect 配置")
    print("=" * 80)

    # 获取 Customer-scoped access token
    print(f"\n📍 获取 Customer-scoped Access Token")
    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.post(
            "https://auth.sandbox.leantech.me/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": APP_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": f"customer.{CUSTOMER_ID}"
            }
        )

        if response.status_code == 200:
            token_data = response.json()
            access_token = token_data["access_token"]
            expires_in = token_data["expires_in"]

            print(f"✅ Access Token 获取成功")
            print(f"   过期时间: {expires_in} 秒 ({expires_in // 60} 分钟)")
            print(f"\n" + "=" * 80)
            print("📋 Lean.connect 配置 (复制到浏览器控制台)")
            print("=" * 80)
            print(f"""
Lean.connect({{
  app_token: '{access_token}',
  customer_id: '{CUSTOMER_ID}',
  permissions: ["identity","accounts","transactions","balance"],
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
""")
            print("=" * 80)
            print("⚠️  注意: Token会在1小时后过期，需要重新生成")
            print("=" * 80)

            # 保存到文件
            with open("lean_connect_config.txt", "w", encoding="utf-8") as f:
                f.write(f"""// Lean.connect 配置 (生成时间: {__import__('datetime').datetime.now()})
// Token 过期时间: {expires_in} 秒

Lean.connect({{
  app_token: '{access_token}',
  customer_id: '{CUSTOMER_ID}',
  permissions: ["identity","accounts","transactions","balance"],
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

// 使用说明:
// 1. 访问 https://dev.leantech.me
// 2. 按 F12 打开控制台
// 3. 复制上面的代码到控制台并回车
// 4. 选择 Lean Mock Bank
// 5. 登录: sanakemmer9923 / zLJxcoBq
// 6. 复制返回的 Entity ID
""")
            print(f"\n✅ 配置已保存到: lean_connect_config.txt")

        else:
            print(f"❌ 失败: {response.status_code}")
            print(f"   响应: {response.text}")

if __name__ == "__main__":
    asyncio.run(generate_config())
