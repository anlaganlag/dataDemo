#!/bin/bash

# 测试新的OAuth凭证

echo "🔐 测试OAuth Token获取..."
echo ""

# 方案1: 使用 'api' scope (标准)
echo "📍 方案1: 使用 'api' scope"
curl -X POST 'https://auth.sandbox.leantech.me/oauth2/token' \
    --header 'Content-Type: application/x-www-form-urlencoded' \
    --data-urlencode 'client_id=87f2555b-4e25-4afd-9400-2f8398698af7' \
    --data-urlencode 'client_secret=38323665303733332d373138622d3437' \
    --data-urlencode 'grant_type=client_credentials' \
    --data-urlencode 'scope=api'

echo ""
echo "---"
echo ""

# 方案2: 使用 customer 相关 scope
echo "📍 方案2: 使用 customer scope"
curl -X POST 'https://auth.sandbox.leantech.me/oauth2/token' \
    --header 'Content-Type: application/x-www-form-urlencoded' \
    --data-urlencode 'client_id=87f2555b-4e25-4afd-9400-2f8398698af7' \
    --data-urlencode 'client_secret=38323665303733332d373138622d3437' \
    --data-urlencode 'grant_type=client_credentials' \
    --data-urlencode 'scope=customer.read customer.write'

echo ""
echo "✅ 测试完成"

