#!/bin/bash

# 配置
AUTH_URL="https://auth.sandbox.leantech.me"
DATA_URL="https://sandbox.leantech.me"
CLIENT_ID="826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET="38323665303733332d373138622d3437"
ENTITY_ID="d9d3687d-bdfc-4cda-b0ce-c9226158e42a"

echo "=== 步骤 1: 获取 Access Token (scope=api) ==="
TOKEN_RESPONSE=$(curl -s -X POST "$AUTH_URL/oauth2/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=$CLIENT_ID" \
  -d "client_secret=$CLIENT_SECRET" \
  -d "grant_type=client_credentials" \
  -d "scope=api")

echo "Token Response: $TOKEN_RESPONSE"
echo

ACCESS_TOKEN=$(echo $TOKEN_RESPONSE | grep -o '"access_token":"[^"]*' | cut -d'"' -f4)

if [ -z "$ACCESS_TOKEN" ]; then
    echo "❌ Failed to get access token!"
    exit 1
fi

echo "✅ Access Token obtained!"
echo "Token (first 50 chars): ${ACCESS_TOKEN:0:50}..."
echo

# 测试身份接口
echo "=== 步骤 2: 测试 Identity 接口 ==="
curl -X POST "$DATA_URL/data/v1/identity" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\"}"
echo
echo

# 测试账户接口
echo "=== 步骤 3: 测试 Accounts 接口 ==="
ACCOUNTS_RESPONSE=$(curl -s -X POST "$DATA_URL/data/v1/accounts" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\"}")
echo "$ACCOUNTS_RESPONSE"
echo

# 提取第一个账户 ID
ACCOUNT_ID=$(echo $ACCOUNTS_RESPONSE | grep -o '"account_id":"[^"]*' | head -1 | cut -d'"' -f4)

if [ -z "$ACCOUNT_ID" ]; then
    echo "❌ Failed to get account_id!"
    exit 1
fi

echo "📌 使用账户 ID: $ACCOUNT_ID"
echo

# 测试余额接口
echo "=== 步骤 4: 测试 Balance 接口 ==="
curl -X POST "$DATA_URL/data/v1/balance" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\", \"account_id\": \"$ACCOUNT_ID\"}"
echo
echo

# 测试交易接口
echo "=== 步骤 5: 测试 Transactions 接口 ==="
TRANSACTIONS_RESPONSE=$(curl -s -X POST "$DATA_URL/data/v1/transactions" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type:   " \
  -d "{\"entity_id\": \"$ENTITY_ID\", \"account_id\": \"$ACCOUNT_ID\"}")

# 统计交易数量
TRANSACTION_COUNT=$(echo $TRANSACTIONS_RESPONSE | grep -o '"transaction_id"' | wc -l)
echo "📊 交易数量: $TRANSACTION_COUNT"
echo

# 显示前3笔交易
echo "前 3 笔交易:"
echo "$TRANSACTIONS_RESPONSE" | grep -o '"description":"[^"]*' | head -3 | cut -d'"' -f4
echo

echo "✅ 测试完成!"
