#!/usr/bin/env python3
"""解析customer-specific OAuth token"""
import json
import base64

# Customer-specific token
access_token = "eyJraWQiOiJlMjY0N2NiYS0xZGVjLTRlMDAtODhlYS03MTk2NDQ4MGNkNjYiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIiLCJhdWQiOiJodHRwczovL2xpbmsuc2FuZGJveC5sZWFudGVjaC5tZSIsIm5iZiI6MTc1OTgwODAyMCwic2NvcGUiOlsiY3VzdG9tZXIucmVhZCIsImJlbmVmaWNpYXJ5LndyaXRlIiwicGF5bWVudC53cml0ZSIsInBheW1lbnQucmVhZCIsImRlc3RpbmF0aW9uLnJlYWQiLCJjb25uZWN0LndyaXRlIiwiY29ubmVjdC5yZWFkIiwiYXBwbGljYXRpb24ucmVhZCIsImJhbmsucmVhZCIsImtleS5yZWFkIl0sImlzcyI6Imh0dHBzOi8vYXV0aC5zYW5kYm94LmxlYW50ZWNoLm1lIiwiY3VzdG9tZXJzIjpbeyJpZCI6IjE2ODFjMzRjLWE4OTUtNDFhZi05MTEwLWUyNGIyNzhmZDY1OSJ9XSwiZXhwIjoxNzU5ODExNjIwLCJpYXQiOjE3NTk4MDgwMjAsImp0aSI6ImUzZmFiYmY3LTViZGItNDE3My1hNzEwLTYxZDc3YzBlYjQzNSIsImFwcGxpY2F0aW9ucyI6W3siaWQiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIifV19.R9IpOkNIGgteMr7pG5bdg9IjdI0UDrkmXe6GiBfXvaIrnQmoLeNNd2CRnRbffmSPk-5idMXKxtrUzGjKjt1ouEWLZJi01FociYDo0iJHkz7VM4c_AxWsgq_XB1RvfX-FuLQhGhLwVaVF3bxUGOafn5yjtfwMJkH17IeVAIILOwiknhcGwhXw3C1-7H0dAZFrxR-cPPp_ROMMXRv7xcJVlMLBi1MPrQZRQmu1JxdTvEsLcs-RFCUqgb04xQr9UNDF6cHg-SwyRd77QSr4zRCl3bKHf4KaDUn0wztiynsmm6WjpBs6Np_I9mdWYbiA57_yy9vj9-2-7tujd2TCaLIE2w"

print("=" * 80)
print("🔐 Customer-Specific OAuth Token 解析")
print("=" * 80)

# 解析JWT
parts = access_token.split('.')
if len(parts) == 3:
    # 解码payload
    payload_part = parts[1]
    # 添加padding
    padding = 4 - len(payload_part) % 4
    if padding != 4:
        payload_part += '=' * padding
    
    decoded = base64.urlsafe_b64decode(payload_part)
    payload = json.loads(decoded)
    
    print("\n📋 Token 基本信息:\n")
    print(f"Subject (App ID):  {payload.get('sub')}")
    print(f"Issuer:            {payload.get('iss')}")
    print(f"Audience:          {payload.get('aud')}")  # 注意这里！
    print(f"Issued At:         {payload.get('iat')} (timestamp)")
    print(f"Expires:           {payload.get('exp')} (timestamp)")
    print(f"Token ID:          {payload.get('jti')}")
    
    print(f"\n🔑 Scopes (权限):")
    for scope in payload.get('scope', []):
        print(f"   ✅ {scope}")
    
    print(f"\n📱 Applications:")
    for app in payload.get('applications', []):
        print(f"   • App ID: {app.get('id')}")
    
    print(f"\n👤 Customers: ⭐ **这是关键！**")
    if 'customers' in payload:
        for customer in payload.get('customers', []):
            print(f"   ✅ Customer ID: {customer.get('id')}")
    else:
        print(f"   ❌ None")

print("\n" + "=" * 80)
print("🔍 与Application-level Token的对比")
print("=" * 80)

print("\n🆚 主要区别:\n")
print("1. Audience (aud):")
print("   Application-level: https://sandbox.leantech.me")
print("   Customer-specific: https://link.sandbox.leantech.me  ⭐")
print("")
print("2. Customers 字段:")
print("   Application-level: None")
print("   Customer-specific: [{'id': '1681c34c-a895-41af-9110-e24b278fd659'}]  ⭐")
print("")
print("3. Scopes:")
print("   Application-level: customer.read, customer.write, payment.read, etc.")
print("   Customer-specific: connect.read, connect.write, application.read, etc.  ⭐")

print("\n" + "=" * 80)
print("💡 这个Token的用途")
print("=" * 80)

print("\n✅ 这是一个 **Customer-Scoped Token**，专门用于:")
print("   • Lean LinkSDK (Lean.connect())")
print("   • 特定客户的银行连接操作")
print("   • 前端SDK配置中的 access_token")
print("")
print("⚠️  注意:")
print("   • Audience 是 link.sandbox.leantech.me (LinkSDK专用)")
print("   • 包含特定的 customer ID")
print("   • 拥有 connect.read 和 connect.write 权限")

print("\n" + "=" * 80)
print("🎯 SDK配置建议")
print("=" * 80)

print("\n根据Lean文档，LinkSDK可能需要两个token:")
print("")
print("方案A: 仅使用 App ID (Portal标准)")
print("---------------------------------------")
print("Lean.connect({")
print(f"  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // App ID")
print(f"  customer_id: '1681c34c-a895-41af-9110-e24b278fd659',")
print("  permissions: ['identity', 'accounts', 'balance', 'transactions'],")
print("  sandbox: true")
print("})")
print("")
print("方案B: 使用 App ID + Customer Token (可能需要)")
print("---------------------------------------")
print("Lean.connect({")
print(f"  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // App ID")
print(f"  access_token: 'eyJraWQi...',  // Customer-specific token")
print(f"  customer_id: '1681c34c-a895-41af-9110-e24b278fd659',")
print("  permissions: ['identity', 'accounts', 'balance', 'transactions'],")
print("  sandbox: true")
print("})")

print("\n💡 建议: 尝试方案B，使用customer-specific token作为access_token")

