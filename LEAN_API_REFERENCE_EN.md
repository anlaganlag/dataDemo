# 🚀 Lean API Complete Reference Documentation

## 📌 Basic Information

### Environment Configuration
| Environment | Auth URL | Data API URL |
|------|----------|--------------|
| **Sandbox** | `https://auth.sandbox.leantech.me` | `https://sandbox.leantech.me` |
| **Production** | `https://auth.leantech.me` | `https://leantech.me` |

### Test Account Information
- **App ID**: `826e0733-718b-473a-a563-fa5b7965604b`
- **Client Secret**: `38323665303733332d373138622d3437`
- **Entity ID**: `d9d3687d-bdfc-4cda-b0ce-c9226158e42a`
- **Test User**: Jordan Ashley Champlin

---

## 🔐 1. Authentication API

### Get Access Token (OAuth2)

**Endpoint**: `POST /oauth2/token`

**Full URL**: `https://auth.sandbox.leantech.me/oauth2/token`

**Request Headers**:
```
Content-Type: application/x-www-form-urlencoded
```

**Request Parameters** (form-urlencoded):
```
client_id=YOUR_APP_ID
client_secret=YOUR_CLIENT_SECRET
grant_type=client_credentials
scope=api
```

**cURL Example**:
```bash
curl -X POST https://auth.sandbox.leantech.me/oauth2/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=826e0733-718b-473a-a563-fa5b7965604b" \
  -d "client_secret=38323665303733332d373138622d3437" \
  -d "grant_type=client_credentials" \
  -d "scope=api"
```

**Success Response** (200 OK):
```json
{
  "access_token": "eyJhbGc...",
  "expires_in": 3600,
  "token_type": "Bearer"
}
```

---

## 👤 2. Identity API

### Get User Identity Information

**Endpoint**: `POST /data/v1/identity`

**Full URL**: `https://sandbox.leantech.me/data/v1/identity`

**Request Headers**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**Request Body**:
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"
}
```

**cURL Example**:
```bash
curl -X POST https://sandbox.leantech.me/data/v1/identity \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"}'
```

**Success Response** (200 OK):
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

## 🏦 3. Accounts API

### Get All Accounts

**Endpoint**: `POST /data/v1/accounts`

**Full URL**: `https://sandbox.leantech.me/data/v1/accounts`

**Request Headers**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**Request Body**:
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"
}
```

**cURL Example**:
```bash
curl -X POST https://sandbox.leantech.me/data/v1/accounts \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"}'
```

**Success Response** (200 OK):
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

## 💰 4. Balance API

### Get Account Balance

**Endpoint**: `POST /data/v1/balance`

**Full URL**: `https://sandbox.leantech.me/data/v1/balance`

**Request Headers**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**Request Body**:
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
}
```

**⚠️ Important**: `account_id` must be a string, arrays are not supported!

**cURL Example**:
```bash
curl -X POST https://sandbox.leantech.me/data/v1/balance \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a", "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"}'
```

**Success Response** (200 OK):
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

## 💳 5. Transactions API

### Get Account Transactions

**Endpoint**: `POST /data/v1/transactions`

**Full URL**: `https://sandbox.leantech.me/data/v1/transactions`

**Request Headers**:
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

**Request Body** (Basic Query):
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
}
```

**Request Body** (With Date Range):
```json
{
  "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8",
  "from_date": "2025-01-01",
  "to_date": "2025-01-31"
}
```

**⚠️ Important**: `account_id` must be a string, arrays are not supported!

**cURL Examples**:
```bash
# Basic query
curl -X POST https://sandbox.leantech.me/data/v1/transactions \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a", "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"}'

# With date range
curl -X POST https://sandbox.leantech.me/data/v1/transactions \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a", "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8", "from_date": "2025-01-01", "to_date": "2025-01-31"}'
```

**Success Response** (200 OK):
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

## 📊 6. API Reference Table

| API | Method | Endpoint | Domain | Requires Token | Parameters |
|------|------|------|------|-----------|------|
| **Authentication** | POST | `/oauth2/token` | `auth.sandbox.leantech.me` | ❌ | client_id, client_secret |
| **Identity** | POST | `/data/v1/identity` | `sandbox.leantech.me` | ✅ | entity_id |
| **Accounts** | POST | `/data/v1/accounts` | `sandbox.leantech.me` | ✅ | entity_id |
| **Balance** | POST | `/data/v1/balance` | `sandbox.leantech.me` | ✅ | entity_id, account_id |
| **Transactions** | POST | `/data/v1/transactions` | `sandbox.leantech.me` | ✅ | entity_id, account_id, [from_date], [to_date] |

---

## ⚠️ Important Notes

### 1. Separate Authentication Domain
- ✅ Authentication: `https://auth.sandbox.leantech.me`
- ✅ Data APIs: `https://sandbox.leantech.me`
- ❌ **Don't mix them up!** This is the most common mistake

### 2. Authentication Format Requirements
- ✅ Content-Type: `application/x-www-form-urlencoded`
- ❌ Do NOT use `application/json`

### 3. account_id Limitations
- ✅ Single account: `"account_id": "xxx"` (string)
- ❌ Multiple accounts: `"account_id": ["xxx", "yyy"]` (arrays not supported)
- 💡 **To query multiple accounts, you must loop through them**

### 4. Token Expiration
- OAuth Token: 1 hour (3600 seconds)
- Must obtain a new token after expiration

### 5. Error Handling
- `401 Unauthorized`: Invalid or expired token
- `400 Bad Request`: Invalid parameter format
- `404 Not Found`: Invalid endpoint path

---

## 🔄 Complete API Flow

```mermaid
graph TD
    A[Start] --> B[Get Access Token]
    B --> C[Get Identity]
    C --> D[Get Accounts List]
    D --> E{Need Balance?}
    E -->|Yes| F[Loop: Each Account]
    F --> G[Get Account Balance]
    G --> F
    E -->|No| H{Need Transactions?}
    H -->|Yes| I[Loop: Each Account]
    I --> J[Get Transactions]
    J --> I
    H -->|No| K[End]
```

---

## 💻 Code Examples

### Python Example

```python
import requests

# 1. Get Access Token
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

# 2. Set request headers
headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}

entity_id = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"

# 3. Get identity information
identity = requests.post(
    "https://sandbox.leantech.me/data/v1/identity",
    headers=headers,
    json={"entity_id": entity_id}
).json()

# 4. Get accounts list
accounts = requests.post(
    "https://sandbox.leantech.me/data/v1/accounts",
    headers=headers,
    json={"entity_id": entity_id}
).json()

# 5. Loop through accounts to get balance and transactions
for account in accounts["payload"]["accounts"]:
    account_id = account["account_id"]

    # Get balance
    balance = requests.post(
        "https://sandbox.leantech.me/data/v1/balance",
        headers=headers,
        json={"entity_id": entity_id, "account_id": account_id}
    ).json()

    # Get transactions
    transactions = requests.post(
        "https://sandbox.leantech.me/data/v1/transactions",
        headers=headers,
        json={"entity_id": entity_id, "account_id": account_id}
    ).json()

    print(f"Account: {account['name']}, Balance: {balance['payload']['balance']}")
```

### JavaScript Example

```javascript
// 1. Get Access Token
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

// 2. Set request headers
const headers = {
  'Authorization': `Bearer ${access_token}`,
  'Content-Type': 'application/json'
};

const entity_id = 'd9d3687d-bdfc-4cda-b0ce-c9226158e42a';

// 3. Get accounts list
const accountsResponse = await fetch('https://sandbox.leantech.me/data/v1/accounts', {
  method: 'POST',
  headers,
  body: JSON.stringify({ entity_id })
});
const accounts = await accountsResponse.json();

// 4. Loop through accounts to get balance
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

## 🧪 Quick Test Script

A complete test script is provided: [test_api_quick.sh](test_api_quick.sh)

```bash
# Run complete test
bash test_api_quick.sh
```

Test coverage:
- ✅ Get Access Token
- ✅ Get Identity
- ✅ Get Accounts List
- ✅ Get Account Balance
- ✅ Get Transactions

---

## 📞 Frequently Asked Questions

### Q1: Why am I getting 404 INVALID_URL?
**A**: Check if you're using the correct domain:
- Authentication: `auth.sandbox.leantech.me`
- Data APIs: `sandbox.leantech.me`

### Q2: Why am I getting 401 Unauthorized?
**A**: Possible reasons:
1. Token expired (1 hour validity)
2. Incorrect token scope (should be `scope=api`)
3. Incorrect Authorization header format

### Q3: Why am I getting 400 INVALID_PARAMETERS?
**A**: Common reasons:
1. `account_id` is incorrect or incomplete
2. `entity_id` is wrong
3. Using an array format for `account_id`

### Q4: How do I get data for multiple accounts?
**A**: You must loop through accounts, batch queries are not supported:
```python
for account in accounts:
    balance = get_balance(entity_id, account['account_id'])
```

### Q5: Can I cache the token?
**A**: Yes, but note:
- Valid for 1 hour
- Recommended to refresh 5 minutes before expiration
- Check expiration before each request

---

## 📚 Related Documentation

- [Complete Testing Guide](MANUAL_TEST_GUIDE_CORRECTED.md)
- [API Flow Documentation](api_flows.md)
- [Test Scripts](test_api_quick.sh)

---

**Document Version**: v1.0
**Last Updated**: 2025-10-07
**Test Status**: ✅ All APIs Verified
