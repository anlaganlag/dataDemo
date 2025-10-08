# 📋 Lean API 手动测试指南 (已修正)

## 测试环境
- **Auth URL**: `https://auth.sandbox.leantech.me` ⚠️ 认证使用独立域名
- **Data API URL**: `https://sandbox.leantech.me`
- **Entity ID**: `d9d3687d-bdfc-4cda-b0ce-c9226158e42a`
- **测试账号**: Jordan Ashley Champlin
- **账户数量**: 3个 (Current, Savings, Credit)

---

## 🔑 步骤 1: 获取 Access Token

### ✅ OAuth2 客户端凭证方式 (正确方法)

**Postman 设置**:
```
Method: POST
URL: https://auth.sandbox.leantech.me/oauth2/token
Headers:
  Content-Type: application/x-www-form-urlencoded

Body (x-www-form-urlencoded):
  client_id: YOUR_APP_ID
  client_secret: YOUR_CLIENT_SECRET
  grant_type: client_credentials
  scope: api
```

**cURL 命令**:
```bash
curl -X POST https://auth.sandbox.leantech.me/oauth2/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=YOUR_APP_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "grant_type=client_credentials" \
  -d "scope=api"
```

**预期响应**:
```json
{
  "access_token": "eyJhbGc...",
  "expires_in": 3600,
  "token_type": "Bearer"
}
```

**✅ 检查点**:
- [ ] 状态码 200
- [ ] 获得 `access_token`
- [ ] `expires_in` 约 3600 秒 (1小时)
- [ ] `token_type` 为 "Bearer"

---

### ⚠️ 常见错误

#### ❌ 错误 1: 使用错误的域名
```
❌ https://sandbox.leantech.me/auth/oauth2/token  (404 INVALID_URL)
✅ https://auth.sandbox.leantech.me/oauth2/token
```
**注意**: 认证端点在 `auth.sandbox.leantech.me` 独立域名!

#### ❌ 错误 2: 使用错误的端点路径
```
❌ POST /auth/v1/authorize  (404 INVALID_URL)
✅ POST /oauth2/token
```

#### ❌ 错误 3: 使用 JSON 格式
```
❌ Content-Type: application/json
✅ Content-Type: application/x-www-form-urlencoded
```

#### ❌ 错误 4: 使用 app_token
```
❌ {"app_token": "xxx"}
✅ client_id=xxx&client_secret=xxx
```

---

## 📊 步骤 2: 获取身份信息

```bash
POST https://sandbox.leantech.me/data/v1/identity
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"
}
```

**cURL 命令**:
```bash
curl -X POST https://sandbox.leantech.me/data/v1/identity \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"}'
```

**预期响应**:
```json
{
  "status": "OK",
  "payload": {
    "full_name": "Jordan Ashley Champlin",
    "first_name": "Jordan",
    "last_name": "Champlin",
    "nationality": "ARE",
    "date_of_birth": "1976-05-27",
    "type": "identity"
  }
}
```

**✅ 检查点**:
- [ ] 状态码 200
- [ ] `status` 为 "OK"
- [ ] 姓名为 "Jordan Ashley Champlin"

---

## 🏦 步骤 3: 获取账户列表

```bash
POST https://sandbox.leantech.me/data/v1/accounts
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"
}
```

**预期响应**:
```json
{
  "status": "OK",
  "payload": [
    {
      "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
      "account_name": "Current Account",
      "account_type": "CURRENT"
    },
    {
      "account_id": "ebdf1394-392b-4dba-a87d-51c0d8446524",
      "account_name": "Savings Account",
      "account_type": "SAVINGS"
    },
    {
      "account_id": "5709efa0-3630-4561-a1d3-60e2173bfb6e",
      "account_name": "Credit Account",
      "account_type": "CREDIT"
    }
  ]
}
```

**✅ 检查点**:
- [ ] 状态码 200
- [ ] 返回 3 个账户
- [ ] 包含 Current, Savings, Credit 账户
- [ ] 每个账户有 `account_id`, `account_name`, `account_type`

**📝 记录账户 ID**:
- Current Account: `2c6460ae-61d3-4bcb-88ae-a2207c3211d8`
- Savings Account: `ebdf1394-392b-4dba-a87d-51c0d8446524`
- Credit Account: `5709efa0-3630-4561-a1d3-60e2173bfb6e`

---

## 💰 步骤 4: 获取账户余额

### 测试 4.1: 单个账户余额 (✅ 支持)

```bash
POST https://sandbox.leantech.me/data/v1/balance
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
}
```

**预期响应**:
```json
{
  "status": "OK",
  "payload": {
    "balance": 986605.85,
    "currency_code": "AED",
    "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
    "account_name": "Current Account",
    "account_type": "CURRENT"
  }
}
```

**✅ 检查点**:
- [ ] 状态码 200
- [ ] 返回余额信息
- [ ] 包含 `balance`, `currency_code`, `account_name`

### 测试 4.2: 多个账户余额 (❌ 不支持)

```bash
POST https://sandbox.leantech.me/data/v1/balance
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": [
    "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
    "ebdf1394-392b-4dba-a87d-51c0d8446524"
  ]
}
```

**预期响应**:
```json
{
  "status": "INVALID_PARAMETERS",
  "message": "field: account_id"
}
```

**✅ 检查点**:
- [ ] 状态码 400
- [ ] 确认不支持数组格式

---

## 💳 步骤 5: 获取交易记录

### 测试 5.1: 单个账户交易 (✅ 支持)

```bash
POST https://sandbox.leantech.me/data/v1/transactions
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
}
```

**预期响应**:
```json
{
  "status": "OK",
  "payload": [
    {
      "transaction_id": "...",
      "description": "ESSO CONVENIENCE 37897",
      "amount": -543.87,
      "currency_code": "AED",
      "posted_date": "2025-01-15"
    }
  ]
}
```

**✅ 检查点**:
- [ ] 状态码 200
- [ ] 返回交易列表
- [ ] 约 249 笔交易记录
- [ ] 包含 `description`, `amount`, `posted_date`

### 测试 5.2: 带日期范围的交易

```bash
POST https://sandbox.leantech.me/data/v1/transactions
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json

{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
  "from_date": "2025-01-01",
  "to_date": "2025-01-31"
}
```

**✅ 检查点**:
- [ ] 返回指定日期范围的交易
- [ ] 交易数量减少

---

## 📝 Postman 完整配置示例

### 1. 创建环境变量
```
auth_url: https://auth.sandbox.leantech.me
data_url: https://sandbox.leantech.me
entity_id: d9d3687d-bdfc-4cda-b0ce-c9226158e42a
account_id: 2c6460ae-61d3-4bcb-88ae-a2207c3211d8
access_token: (留空,从步骤1获取后填入)
```

### 2. 请求 1: 获取 Token
```
Method: POST
URL: {{auth_url}}/oauth2/token
Headers:
  Content-Type: application/x-www-form-urlencoded
Body (x-www-form-urlencoded):
  client_id: YOUR_APP_ID
  client_secret: YOUR_CLIENT_SECRET
  grant_type: client_credentials
  scope: api

Tests (自动保存 token):
pm.test("Save access token", function () {
    var jsonData = pm.response.json();
    pm.environment.set("access_token", jsonData.access_token);
});
```

### 3. 请求 2: 获取身份
```
Method: POST
URL: {{data_url}}/data/v1/identity
Headers:
  Authorization: Bearer {{access_token}}
  Content-Type: application/json
Body (raw JSON):
{
  "entity_id": "{{entity_id}}"
}
```

### 4. 请求 3: 获取账户
```
Method: POST
URL: {{data_url}}/data/v1/accounts
Headers:
  Authorization: Bearer {{access_token}}
  Content-Type: application/json
Body (raw JSON):
{
  "entity_id": "{{entity_id}}"
}
```

### 5. 请求 4: 获取余额
```
Method: POST
URL: {{data_url}}/data/v1/balance
Headers:
  Authorization: Bearer {{access_token}}
  Content-Type: application/json
Body (raw JSON):
{
  "entity_id": "{{entity_id}}",
  "account_id": "{{account_id}}"
}
```

### 6. 请求 5: 获取交易
```
Method: POST
URL: {{data_url}}/data/v1/transactions
Headers:
  Authorization: Bearer {{access_token}}
  Content-Type: application/json
Body (raw JSON):
{
  "entity_id": "{{entity_id}}",
  "account_id": "{{account_id}}"
}
```

---

## 🛠️ cURL 完整测试脚本

```bash
#!/bin/bash

# 配置
AUTH_URL="https://auth.sandbox.leantech.me"
DATA_URL="https://sandbox.leantech.me"
CLIENT_ID="YOUR_APP_ID"
CLIENT_SECRET="YOUR_CLIENT_SECRET"
ENTITY_ID="d9d3687d-bdfc-4cda-b0ce-c9226158e42a"

# 1. 获取 Access Token
echo "=== 步骤 1: 获取 Access Token ==="
TOKEN_RESPONSE=$(curl -s -X POST "$AUTH_URL/oauth2/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=$CLIENT_ID" \
  -d "client_secret=$CLIENT_SECRET" \
  -d "grant_type=client_credentials" \
  -d "scope=api")

ACCESS_TOKEN=$(echo $TOKEN_RESPONSE | grep -o '"access_token":"[^"]*' | cut -d'"' -f4)
echo "✅ Token: $ACCESS_TOKEN"
echo

# 2. 获取身份信息
echo "=== 步骤 2: 获取身份信息 ==="
curl -X POST "$DATA_URL/data/v1/identity" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\"}" | jq
echo

# 3. 获取账户列表
echo "=== 步骤 3: 获取账户列表 ==="
ACCOUNTS_RESPONSE=$(curl -s -X POST "$DATA_URL/data/v1/accounts" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\"}")
echo $ACCOUNTS_RESPONSE | jq

# 提取第一个账户 ID
ACCOUNT_ID=$(echo $ACCOUNTS_RESPONSE | grep -o '"account_id":"[^"]*' | head -1 | cut -d'"' -f4)
echo "📌 使用账户: $ACCOUNT_ID"
echo

# 4. 获取余额
echo "=== 步骤 4: 获取余额 ==="
curl -X POST "$DATA_URL/data/v1/balance" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\", \"account_id\": \"$ACCOUNT_ID\"}" | jq
echo

# 5. 获取交易
echo "=== 步骤 5: 获取交易 ==="
curl -X POST "$DATA_URL/data/v1/transactions" \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\", \"account_id\": \"$ACCOUNT_ID\"}" | jq

echo "✅ 测试完成!"
```

**使用方法**:
```bash
chmod +x test_lean_api.sh
./test_lean_api.sh
```

---

## 📝 测试总结表

| 接口 | 方法 | 端点 | 支持状态 | 参数要求 |
|------|------|------|---------|---------|
| OAuth 认证 | POST | `/oauth2/token` | ✅ | `client_id`, `client_secret`, `grant_type`, `scope` |
| 身份信息 | POST | `/data/v1/identity` | ✅ | `entity_id` |
| 账户列表 | POST | `/data/v1/accounts` | ✅ | `entity_id` |
| 单账户余额 | POST | `/data/v1/balance` | ✅ | `entity_id` + 单个 `account_id` |
| 多账户余额 | POST | `/data/v1/balance` | ❌ | 不支持数组 |
| 单账户交易 | POST | `/data/v1/transactions` | ✅ | `entity_id` + 单个 `account_id` |
| 多账户交易 | POST | `/data/v1/transactions` | ❌ | 不支持数组 |

---

## ⚠️ 重要发现

1. **认证使用独立域名** ⭐️ 最容易出错的地方!
   - ❌ 错误: `https://sandbox.leantech.me/auth/oauth2/token`
   - ✅ 正确: `https://auth.sandbox.leantech.me/oauth2/token`
   - 📌 **认证和数据 API 使用不同的域名**:
     - 认证: `auth.sandbox.leantech.me`
     - 数据: `sandbox.leantech.me`

2. **认证端点路径已修正**
   - ❌ `/auth/v1/authorize` (404)
   - ✅ `/oauth2/token` (标准 OAuth2)

3. **必须使用 form-urlencoded 格式**
   - ❌ JSON: `{"app_token": "xxx"}`
   - ✅ Form: `client_id=xxx&client_secret=xxx`

4. **Balance 和 Transactions 只支持单个 account_id**
   - ✅ 字符串格式: `"account_id": "xxx"`
   - ❌ 数组格式: `"account_id": ["xxx", "yyy"]`

5. **获取多账户数据需要循环调用**
   ```python
   accounts = get_accounts(entity_id)
   for account in accounts:
       balance = get_balance(entity_id, account['account_id'])
       transactions = get_transactions(entity_id, account['account_id'])
   ```

---

## ✅ 测试完成检查清单

- [ ] 成功获取 OAuth Token (使用 `/oauth2/token`)
- [ ] 获取身份信息成功
- [ ] 获取 3 个账户成功
- [ ] 单账户余额查询成功
- [ ] 多账户余额查询失败 (400)
- [ ] 单账户交易查询成功
- [ ] 多账户交易查询失败 (400)
- [ ] 了解需要循环调用获取多账户数据

---

**测试完成后,你应该清楚知道**:
1. ✅ 正确的认证端点和格式
2. ✅ 所有主要 Data API 都可以正常工作
3. ⚠️ Balance/Transactions 不支持批量查询
4. 💡 需要循环调用获取多个账户的数据
