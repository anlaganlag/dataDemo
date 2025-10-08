# Email Response - Test Data Request

## 📧 建议回复内容

---

**Subject**: RE: Mock Data for Transaction Testing

Hi [Customer Name],

Thank you for reaching out! Yes, we can definitely help you test transaction-level data and categorization.

## ✅ Available Test Data

We have a **sandbox environment** with pre-populated test accounts that include:

### 📊 Test Account Details
- **Entity ID**: `d9d3687d-bdfc-4cda-b0ce-c9226158e42a`
- **Test User**: Jordan Ashley Champlin
- **Number of Accounts**: 3 accounts
  - Current Account
  - Savings Account
  - Credit Account

### 📅 Historical Data Available
- **Transaction Count**: ~249 transactions per account
- **Date Range**: Multiple months of historical data
- **Transaction Types**:
  - Debit transactions (expenses)
  - Credit transactions (income)
  - International transactions

### 🏷️ Transaction Categories
Each transaction includes:
- `description` - Merchant/transaction description
- `amount` - Transaction amount
- `currency_code` - Currency (e.g., AED, USD)
- `posted_date` - Transaction date
- `category` - Transaction category (e.g., Transport, Shopping, Food & Dining, etc.)
- `type` - Transaction type (debit/credit)

### 📝 Sample Transaction Structure
```json
{
  "transaction_id": "txn_123456",
  "description": "ESSO CONVENIENCE 37897 WEST VANCOUVE CAN",
  "amount": -543.87,
  "currency_code": "AED",
  "posted_date": "2025-01-15",
  "category": "Transport",
  "type": "debit"
}
```

---

## 🚀 How to Access Test Data

### Option 1: Use Our Testing Portal
We've created a simple web application that visualizes the test data:
- Transaction analysis dashboard
- Category breakdown
- Monthly spending trends

### Option 2: Direct API Access
We can provide you with:
1. **API Credentials** (client_id, client_secret)
2. **Entity ID** for test account
3. **API Documentation** with sample requests
4. **Postman Collection** for quick testing

### Option 3: Data Export
If you prefer, we can export the test data as:
- JSON format
- CSV format
- Excel format

---

## 📚 Resources We Can Provide

1. **Complete API Reference** ([LEAN_API_REFERENCE.md](LEAN_API_REFERENCE.md))
   - All available endpoints
   - Request/response examples
   - Authentication flow

2. **Testing Script** ([test_api_quick.sh](test_api_quick.sh))
   - Automated test for all endpoints
   - Returns all transaction data

3. **Sample Application** ([mvp_app.py](mvp_app.py))
   - Working example of data ingestion
   - Transaction categorization
   - Data visualization

4. **Manual Testing Guide** ([MANUAL_TEST_GUIDE_CORRECTED.md](MANUAL_TEST_GUIDE_CORRECTED.md))
   - Step-by-step API testing
   - Postman setup instructions
   - Common troubleshooting

---

## 🧪 Quick Start Testing

### Step 1: Get Access Token
```bash
curl -X POST https://auth.sandbox.leantech.me/oauth2/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "grant_type=client_credentials" \
  -d "scope=api"
```

### Step 2: Fetch Transactions
```bash
curl -X POST https://sandbox.leantech.me/data/v1/transactions \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
    "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
  }'
```

### Step 3: Analyze Categories
The response includes categorized transactions ready for ingestion into your system.

---

## 💡 Additional Options

If the current test data doesn't meet your needs, we can:

1. **Create Custom Test Accounts**
   - Specific date ranges
   - Custom transaction volumes
   - Specific merchant categories

2. **Provide More Historical Data**
   - Extend date range to 6-12 months
   - Add more transaction types

3. **Customize Categories**
   - Add specific merchant categories
   - Custom transaction patterns

---

## 📞 Next Steps

Please let us know:
1. Which option works best for you (Portal / API / Export)?
2. Do you need custom test data specifications?
3. When would you like to start testing?

We can also schedule a call to walk through the data structure and integration process.

Looking forward to hearing from you!

Best regards,
[Your Name]

---

## 📎 Attachments
- API Reference Guide
- Sample Transaction Data (JSON)
- Postman Collection
- Quick Start Guide

