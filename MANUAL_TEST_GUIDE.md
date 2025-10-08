# 📋 Lean API 手动测试指南

## 测试环境
- **Base URL**: `https://sandbox.leantech.me`
- **Entity ID**: `d9d3687d-bdfc-4cda-b0ce-c9226158e42a`
- **测试账号**: Jordan Ashley Champlin
- **账户数量**: 3个 (Current, Savings, Credit)

---

## 🔑 步骤 1: 获取 Access Token

### 方法 1: OAuth Token (推荐用于生产环境)
```bash
POST https://sandbox.leantech.me/auth/v1/authorize
Content-Type: application/json

{
  "app_token": "你的APP_TOKEN",
  "scope": "api"
}
```

**预期响应**:
```json
{
  "access_token": "eyJhbGc...",
  "expires_in": 3600,
  "token_type": "Bearer"
}
```

### 方法 2: API Token (推荐用于开发测试)
```bash
POST https://sandbox.leantech.me/auth/v1/authorize/api-token
Content-Type: application/json

{
  "app_token": "你的APP_TOKEN",
  "scope": "api"
}
```

**预期响应**:
```json
{
  "access_token": "ln_api_sk_...",
  "expires_in": 31536000,
  "token_type": "ApiKey"
}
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

### 测试 5.3: 多个账户交易 (❌ 不支持)

```bash
POST https://sandbox.leantech.me/data/v1/transactions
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

## 🔍 步骤 6: 测试 Entities 端点 (预期失败)

### 测试各种可能的路径:

```bash
# 测试 1
GET https://sandbox.leantech.me/entities/v1
Authorization: Bearer YOUR_ACCESS_TOKEN

# 测试 2
GET https://sandbox.leantech.me/connect/v1/entities
Authorization: Bearer YOUR_ACCESS_TOKEN

# 测试 3
GET https://sandbox.leantech.me/data/v1/entities
Authorization: Bearer YOUR_ACCESS_TOKEN

# 测试 4
GET https://sandbox.leantech.me/entities/v1/d9d3687d-bdfc-4cda-b0ce-c9226158e42a
Authorization: Bearer YOUR_ACCESS_TOKEN
```

**预期响应**: 全部 404

**✅ 检查点**:
- [ ] 所有请求返回 404
- [ ] 确认没有 entities 列表端点

---

## 📝 测试总结表

| 接口 | 方法 | 端点 | 支持状态 | 参数要求 |
|------|------|------|---------|---------|
| 身份信息 | POST | `/data/v1/identity` | ✅ | `entity_id` |
| 账户列表 | POST | `/data/v1/accounts` | ✅ | `entity_id` |
| 单账户余额 | POST | `/data/v1/balance` | ✅ | `entity_id` + 单个 `account_id` |
| 多账户余额 | POST | `/data/v1/balance` | ❌ | 不支持数组 |
| 单账户交易 | POST | `/data/v1/transactions` | ✅ | `entity_id` + 单个 `account_id` |
| 多账户交易 | POST | `/data/v1/transactions` | ❌ | 不支持数组 |
| Entities 列表 | GET | `/entities/*` | ❌ | 端点不存在 |

---

## ⚠️ 重要发现

1. **Balance 和 Transactions 只支持单个 account_id**
   - ✅ 字符串格式: `"account_id": "xxx"`
   - ❌ 数组格式: `"account_id": ["xxx", "yyy"]`

2. **获取多账户数据需要循环调用**
   ```python
   accounts = get_accounts(entity_id)
   for account in accounts:
       balance = get_balance(entity_id, account['account_id'])
       transactions = get_transactions(entity_id, account['account_id'])
   ```

3. **没有 Entities 列表端点**
   - 需要在应用层面管理 `entity_id`
   - 建议存储用户的 `entity_id` 到数据库

---

## 🛠️ 推荐测试工具

### Postman
1. 导入上述请求到 Postman
2. 设置环境变量:
   - `base_url`: `https://sandbox.leantech.me`
   - `access_token`: 从步骤1获取
   - `entity_id`: `d9d3687d-bdfc-4cda-b0ce-c9226158e42a`

### cURL
```bash
# 设置变量
export BASE_URL="https://sandbox.leantech.me"
export TOKEN="YOUR_ACCESS_TOKEN"
export ENTITY_ID="d9d3687d-bdfc-4cda-b0ce-c9226158e42a"

# 测试身份信息
curl -X POST "$BASE_URL/data/v1/identity" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"entity_id\": \"$ENTITY_ID\"}"
```

### Python 脚本
运行现有的测试脚本:
```bash
python test_remaining_apis.py
```

---

## ✅ 测试完成检查清单

- [ ] 成功获取 OAuth/API Token
- [ ] 获取身份信息成功
- [ ] 获取 3 个账户成功
- [ ] 单账户余额查询成功
- [ ] 多账户余额查询失败 (400)
- [ ] 单账户交易查询成功
- [ ] 多账户交易查询失败 (400)
- [ ] 确认无 Entities 列表端点 (404)
- [ ] 了解需要循环调用获取多账户数据

---

**测试完成后,你应该清楚知道**:
1. ✅ 所有主要 Data API 都可以正常工作
2. ⚠️ Balance/Transactions 不支持批量查询
3. 💡 需要循环调用获取多个账户的数据
4. 📌 没有 Entities 列表接口,需要应用层管理
