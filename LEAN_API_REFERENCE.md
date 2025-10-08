# 🚀 Lean API 完整参考文档

## 📌 基本信息

### 环境配置
| 环境 | Auth URL | Data API URL |
|------|----------|--------------|
| **Sandbox** | `https://auth.sandbox.leantech.me` | `https://sandbox.leantech.me` |
| **Production** | `https://auth.leantech.me` | `https://leantech.me` |

### 测试账号信息
- **App ID**: `826e0733-718b-473a-a563-fa5b7965604b`
- **Client Secret**: `38323665303733332d373138622d3437`
- **Entity ID**: `d9d3687d-bdfc-4cda-b0ce-c9226158e42a`
- **测试用户**: Jordan Ashley Champlin

---

## 🔐 1. 认证接口

### 获取 Access Token (OAuth2)

**端点**: `POST /oauth2/token`

**完整 URL**: `https://auth.sandbox.leantech.me/oauth2/token`

**请求头**:
```
Content-Type: application/x-www-form-urlencoded
```

**请求参数** (form-urlencoded):
```
client_id=YOUR_APP_ID
client_secret=YOUR_CLIENT_SECRET
grant_type=client_credentials
scope=api
```

**cURL 示例**:
```bash
curl -X POST https://auth.sandbox.leantech.me/oauth2/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=826e0733-718b-473a-a563-fa5b7965604b" \
  -d "client_secret=38323665303733332d373138622d3437" \
  -d "grant_type=client_credentials" \
  -d "scope=api"
```

**成功响应** (200 OK):
```json
{
  "access_token": "eyJhbGc...",
  "expires_in": 3600,
  "token_type": "Bearer"
}
```

---

## 👤 2. 身份信息接口

### 获取用户身份信息

**端点**: `POST /data/v1/identity`

**完整 URL**: `https://sandbox.leantech.me/data/v1/identity`

**请求头**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**请求体**:
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"
}
```

**cURL 示例**:
```bash
curl -X POST https://sandbox.leantech.me/data/v1/identity \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"}'
```

**成功响应** (200 OK):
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
  },
  "message": "Data successfully retrieved"
}
```

---

## 🏦 3. 账户列表接口

### 获取所有账户

**端点**: `POST /data/v1/accounts`

**完整 URL**: `https://sandbox.leantech.me/data/v1/accounts`

**请求头**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**请求体**:
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"
}
```

**cURL 示例**:
```bash
curl -X POST https://sandbox.leantech.me/data/v1/accounts \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"}'
```

**成功响应** (200 OK):
```json
{
  "status": "OK",
  "payload": {
    "accounts": [
      {
        "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
        "name": "Current Account",
        "account_type": "CURRENT",
        "currency": "AED",
        "bank_identifier": "EBILAEAD"
      },
      {
        "account_id": "ebdf1394-392b-4dba-a87d-51c0d8446524",
        "name": "Savings Account",
        "account_type": "SAVINGS",
        "currency": "AED"
      },
      {
        "account_id": "5709efa0-3630-4561-a1d3-60e2173bfb6e",
        "name": "Credit Account",
        "account_type": "CREDIT",
        "currency": "AED"
      }
    ]
  }
}
```

---

## 💰 4. 账户余额接口

### 获取单个账户余额

**端点**: `POST /data/v1/balance`

**完整 URL**: `https://sandbox.leantech.me/data/v1/balance`

**请求头**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**请求体**:
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
}
```

**⚠️ 重要**: `account_id` 必须是字符串,不支持数组!

**cURL 示例**:
```bash
curl -X POST https://sandbox.leantech.me/data/v1/balance \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a", "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"}'
```

**成功响应** (200 OK):
```json
{
  "status": "OK",
  "payload": {
    "balance": 986605.85,
    "currency_code": "AED",
    "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
    "account_name": "Current Account",
    "account_type": "CURRENT",
    "type": "balance"
  }
}
```

---

## 💳 5. 交易记录接口

### 获取账户交易记录

**端点**: `POST /data/v1/transactions`

**完整 URL**: `https://sandbox.leantech.me/data/v1/transactions`

**请求头**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**请求体** (基本查询):
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
}
```

**请求体** (带日期范围):
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
  "from_date": "2025-01-01",
  "to_date": "2025-01-31"
}
```

**⚠️ 重要**: `account_id` 必须是字符串,不支持数组!

**cURL 示例**:
```bash
# 基本查询
curl -X POST https://sandbox.leantech.me/data/v1/transactions \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a", "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"}'

# 带日期范围
curl -X POST https://sandbox.leantech.me/data/v1/transactions \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a", "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8", "from_date": "2025-01-01", "to_date": "2025-01-31"}'
```

**成功响应** (200 OK):
```json
{
  "status": "OK",
  "payload": {
    "transactions": [
      {
        "transaction_id": "txn_123456",
        "description": "ESSO CONVENIENCE 37897 WEST VANCOUVE CAN",
        "amount": -543.87,
        "currency_code": "AED",
        "posted_date": "2025-01-15",
        "category": "Transport",
        "type": "debit"
      },
      {
        "transaction_id": "txn_123457",
        "description": "ABU DHABI TOURISM AUTHORI DUBAI ARE",
        "amount": -214.94,
        "currency_code": "AED",
        "posted_date": "2025-01-14",
        "type": "debit"
      }
    ]
  }
}
```

---

## 📊 6. API 对照表

| 接口 | 方法 | 端点 | 域名 | 需要 Token | 参数 |
|------|------|------|------|-----------|------|
| **认证** | POST | `/oauth2/token` | `auth.sandbox.leantech.me` | ❌ | client_id, client_secret |
| **身份信息** | POST | `/data/v1/identity` | `sandbox.leantech.me` | ✅ | entity_id |
| **账户列表** | POST | `/data/v1/accounts` | `sandbox.leantech.me` | ✅ | entity_id |
| **账户余额** | POST | `/data/v1/balance` | `sandbox.leantech.me` | ✅ | entity_id, account_id |
| **交易记录** | POST | `/data/v1/transactions` | `sandbox.leantech.me` | ✅ | entity_id, account_id, [from_date], [to_date] |

---

## ⚠️ 重要注意事项

### 1. 认证域名独立
- ✅ 认证: `https://auth.sandbox.leantech.me`
- ✅ 数据: `https://sandbox.leantech.me`
- ❌ **不要混淆!** 这是最常见的错误

### 2. 认证格式要求
- ✅ Content-Type: `application/x-www-form-urlencoded`
- ❌ 不要使用 `application/json`

### 3. account_id 限制
- ✅ 单个账户: `"account_id": "xxx"` (字符串)
- ❌ 多个账户: `"account_id": ["xxx", "yyy"]` (不支持数组)
- 💡 **需要查询多个账户时,必须循环调用**

### 4. Token 有效期
- OAuth Token: 1小时 (3600秒)
- 过期后需重新获取

### 5. 错误处理
- `401 Unauthorized`: Token 无效或过期
- `400 Bad Request`: 参数格式错误
- `404 Not Found`: 端点路径错误

---

## 🔄 完整调用流程

```mermaid
graph TD
    A[开始] --> B[获取 Access Token]
    B --> C[获取身份信息]
    C --> D[获取账户列表]
    D --> E{需要查询余额?}
    E -->|是| F[循环: 每个账户]
    F --> G[获取账户余额]
    G --> F
    E -->|否| H{需要查询交易?}
    H -->|是| I[循环: 每个账户]
    I --> J[获取交易记录]
    J --> I
    H -->|否| K[结束]
```

---

## 💻 代码示例

### Python 示例

```python
import requests

# 1. 获取 Access Token
auth_response = requests.post(
    "https://auth.sandbox.leantech.me/oauth2/token",
    headers={"Content-Type": "application/x-www-form-urlencoded"},
    data={
        "client_id": "826e0733-718b-473a-a563-fa5b7965604b",
        "client_secret": "38323665303733332d373138622d3437",
        "grant_type": "client_credentials",
        "scope": "api"
    }
)
access_token = auth_response.json()["access_token"]

# 2. 设置请求头
headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}

entity_id = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"

# 3. 获取身份信息
identity = requests.post(
    "https://sandbox.leantech.me/data/v1/identity",
    headers=headers,
    json={"entity_id": entity_id}
).json()

# 4. 获取账户列表
accounts = requests.post(
    "https://sandbox.leantech.me/data/v1/accounts",
    headers=headers,
    json={"entity_id": entity_id}
).json()

# 5. 循环获取每个账户的余额和交易
for account in accounts["payload"]["accounts"]:
    account_id = account["account_id"]

    # 获取余额
    balance = requests.post(
        "https://sandbox.leantech.me/data/v1/balance",
        headers=headers,
        json={"entity_id": entity_id, "account_id": account_id}
    ).json()

    # 获取交易
    transactions = requests.post(
        "https://sandbox.leantech.me/data/v1/transactions",
        headers=headers,
        json={"entity_id": entity_id, "account_id": account_id}
    ).json()

    print(f"账户: {account['name']}, 余额: {balance['payload']['balance']}")
```

### JavaScript 示例

```javascript
// 1. 获取 Access Token
const authResponse = await fetch('https://auth.sandbox.leantech.me/oauth2/token', {
  method: 'POST',
  headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({
    client_id: '826e0733-718b-473a-a563-fa5b7965604b',
    client_secret: '38323665303733332d373138622d3437',
    grant_type: 'client_credentials',
    scope: 'api'
  })
});
const { access_token } = await authResponse.json();

// 2. 设置请求头
const headers = {
  'Authorization': `Bearer ${access_token}`,
  'Content-Type': 'application/json'
};

const entity_id = 'd9d3687d-bdfc-4cda-b0ce-c9226158e42a';

// 3. 获取账户列表
const accountsResponse = await fetch('https://sandbox.leantech.me/data/v1/accounts', {
  method: 'POST',
  headers,
  body: JSON.stringify({ entity_id })
});
const accounts = await accountsResponse.json();

// 4. 循环获取每个账户的余额
for (const account of accounts.payload.accounts) {
  const balanceResponse = await fetch('https://sandbox.leantech.me/data/v1/balance', {
    method: 'POST',
    headers,
    body: JSON.stringify({
      entity_id,
      account_id: account.account_id
    })
  });
  const balance = await balanceResponse.json();
  console.log(`${account.name}: ${balance.payload.balance}`);
}
```

---

## 🧪 快速测试脚本

已提供完整测试脚本: [test_api_quick.sh](test_api_quick.sh)

```bash
# 运行完整测试
bash test_api_quick.sh
```

测试内容:
- ✅ 获取 Access Token
- ✅ 获取身份信息
- ✅ 获取账户列表
- ✅ 获取账户余额
- ✅ 获取交易记录

---

## 📞 常见问题

### Q1: 为什么返回 404 INVALID_URL?
**A**: 检查是否使用了正确的域名:
- 认证: `auth.sandbox.leantech.me`
- 数据: `sandbox.leantech.me`

### Q2: 为什么返回 401 Unauthorized?
**A**: 可能原因:
1. Token 过期 (1小时有效期)
2. Token scope 不正确 (应该是 `scope=api`)
3. Authorization header 格式错误

### Q3: 为什么返回 400 INVALID_PARAMETERS?
**A**: 常见原因:
1. `account_id` 格式错误或不完整
2. `entity_id` 错误
3. 使用了数组格式的 `account_id`

### Q4: 如何获取多个账户的数据?
**A**: 必须循环调用,不支持批量查询:
```python
for account in accounts:
    balance = get_balance(entity_id, account['account_id'])
```

### Q5: Token 可以缓存吗?
**A**: 可以,但注意:
- 有效期 1 小时
- 建议在过期前 5 分钟刷新
- 每次请求前检查是否过期

---

## 📚 相关文档

- [完整测试指南](MANUAL_TEST_GUIDE_CORRECTED.md)
- [API 调用流程](api_flows.md)
- [测试脚本](test_api_quick.sh)

---

**文档版本**: v1.0
**最后更新**: 2025-10-07
**测试状态**: ✅ 所有接口已验证
