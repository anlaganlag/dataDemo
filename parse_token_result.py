#!/usr/bin/env python3
"""解析OAuth token结果"""
import json
import base64

# 从curl结果提取的token
access_token = "eyJraWQiOiJlMjY0N2NiYS0xZGVjLTRlMDAtODhlYS03MTk2NDQ4MGNkNjYiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIiLCJhdWQiOiJodHRwczovL3NhbmRib3gubGVhbnRlY2gubWUiLCJuYmYiOjE3NTk4MDU3OTYsInNjb3BlIjpbImN1c3RvbWVyLnJlYWQiLCJjdXN0b21lci53cml0ZSIsInJlZnVuZHMucmVhZCIsImRlc3RpbmF0aW9uLndyaXRlIiwicmVmdW5kcy53cml0ZSIsImJhbmsucmVhZCIsIndlYmhvb2sucmVhZCIsInBheW1lbnQucmVhZCIsImludGVudC53cml0ZSIsImRlc3RpbmF0aW9uLnJlYWQiLCJwYXlvdXQud3JpdGUiLCJkZXBvc2l0LnJlYWQiLCJkYXRhLnJlYWQiLCJwYXlvdXQucmVhZCIsInJlY29uY2lsaWF0aW9uLnJlYWQiXSwiaXNzIjoiaHR0cHM6Ly9hdXRoLnNhbmRib3gubGVhbnRlY2gubWUiLCJleHAiOjE3NTk4MDkzOTYsImlhdCI6MTc1OTgwNTc5NiwianRpIjoiY2FjY2U5MmMtMjE1OC00YWEwLTg1MTUtYWZlN2YyYWVmOTM3IiwiYXBwbGljYXRpb25zIjpbeyJpZCI6IjgyNmUwNzMzLTcxOGItNDczYS1hNTYzLWZhNWI3OTY1NjA0YiJ9XX0.b_swPfIqy1piJmC6NV7X95qFM3OvJgq4Jd56mzPcjjsXp9AyqyjH9unqBUjlDjXRDwET4Vb24zSQn70WSZITIG3CaHB0MwYPHYak1E3LcMy3Bb2ESl1lT8v0viecXV3ocTYydC9Rqwqn24zhuGawtS2l5d1IW33snaG-SE5Z6pn3wFnFnTjpdxmhml6Wa9mWZNzkzSTYxtt4xxDCXIl7rKUxmX6Hgw5wWObFqjBKGvjj6IF5AuDcPou4iK5tk33BpNLVMivPTK6TMJlD1hsrxGZ0yq8XM2bg5_kpVBf21vask3cAn0idzL8LGdzRUm5xQLEy5_Pzw1UrRskpZW2HnA"

print("=" * 70)
print("🔐 OAuth Token 解析结果")
print("=" * 70)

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
    
    print("\n📋 Token 内容:\n")
    print(f"Subject (App ID):  {payload.get('sub')}")
    print(f"Issuer:            {payload.get('iss')}")
    print(f"Audience:          {payload.get('aud')}")
    print(f"Issued At:         {payload.get('iat')} (timestamp)")
    print(f"Expires:           {payload.get('exp')} (timestamp)")
    print(f"Token ID:          {payload.get('jti')}")
    
    print(f"\n🔑 Scopes (权限):")
    for scope in payload.get('scope', []):
        print(f"   ✅ {scope}")
    
    print(f"\n📱 Applications:")
    for app in payload.get('applications', []):
        print(f"   • App ID: {app.get('id')}")
    
    if 'customers' in payload:
        print(f"\n👤 Customers:")
        for customer in payload.get('customers', []):
            print(f"   • Customer ID: {customer.get('id')}")
    else:
        print(f"\n👤 Customers: None (Application-level token)")

print("\n" + "=" * 70)
print("✅ Token 验证")
print("=" * 70)

print("\n这是一个 Application-level token，具有以下权限：")
print("✅ 可以创建 Customer")
print("✅ 可以读写 Customer 数据")
print("✅ 可以访问 Bank 数据")
print("✅ 可以接收 Webhook")
print("✅ 可以处理支付、退款等操作")

print("\n💡 这个token适用于后端API调用，用于管理您的应用。")
print("💡 它不是customer-specific的，所以不包含特定客户信息。")

