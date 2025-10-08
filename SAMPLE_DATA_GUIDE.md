# 📊 Lean API - Sample Test Data Guide

## 🎯 Overview

This guide provides information about the test data available in the Lean sandbox environment for transaction-level testing and categorization.

---

## 📦 Available Test Data

### Test Account Information

| Field | Value |
|-------|-------|
| **Entity ID** | `d9d3687d-bdfc-4cda-b0ce-c9226158e42a` |
| **User Name** | Jordan Ashley Champlin |
| **Date of Birth** | 1976-05-27 |
| **Nationality** | ARE (United Arab Emirates) |
| **Number of Accounts** | 3 |

### Account Details

#### 1. Current Account
- **Account ID**: `2c6460ae-61d3-4bcb-88ae-a2207c3211d8`
- **Type**: CURRENT
- **Currency**: AED
- **Balance**: ~986,605.85 AED
- **Transactions**: ~249 transactions

#### 2. Savings Account
- **Account ID**: `ebdf1394-392b-4dba-a87d-51c0d8446524`
- **Type**: SAVINGS
- **Currency**: AED
- **Transactions**: Available

#### 3. Credit Account
- **Account ID**: `5709efa0-3630-4561-a1d3-60e2173bfb6e`
- **Type**: CREDIT
- **Currency**: AED
- **Transactions**: Available

---

## 📅 Transaction Data Characteristics

### Date Range
- **Historical Data**: Multiple months of transaction history
- **Date Format**: YYYY-MM-DD (e.g., "2025-01-15")
- **Coverage**: Recent months with continuous data

### Transaction Volume
- **Total Transactions**: ~249 per account
- **Transaction Types**: Mixed (debit/credit)
- **Frequency**: Daily transactions

### Currency Support
- **Primary**: AED (United Arab Emirates Dirham)
- **International**: Some international transactions in foreign currencies

---

## 🏷️ Transaction Categories

### Available Categories
The test data includes transactions categorized across various types:

1. **Transport** 🚗
   - Gas stations (ESSO, Shell)
   - Parking
   - Public transport

2. **Food & Dining** 🍽️
   - Restaurants
   - Cafes
   - Food delivery

3. **Shopping** 🛍️
   - Retail stores
   - Online shopping
   - Department stores

4. **Entertainment** 🎬
   - Tourism attractions
   - Events
   - Subscriptions

5. **Bills & Utilities** 💡
   - Phone bills
   - Internet
   - Utilities

6. **Services** 🔧
   - Professional services
   - Maintenance
   - Subscriptions

7. **Education** 📚
   - Schools (e.g., KIDS CARE NURSERY)
   - Courses
   - Books

8. **Healthcare** 🏥
   - Hospitals
   - Pharmacies
   - Medical services

9. **Transfer** 💸
   - Bank transfers
   - Zakat payments
   - P2P transfers

10. **Uncategorized** ❓
    - Other transactions

---

## 📊 Transaction Data Structure

### Complete Transaction Object

```json
{
  "transaction_id": "txn_123456789",
  "description": "ESSO CONVENIENCE 37897 WEST VANCOUVE CAN",
  "amount": -543.87,
  "currency_code": "AED",
  "posted_date": "2025-01-15",
  "value_date": "2025-01-15",
  "category": "Transport",
  "type": "debit",
  "merchant": {
    "name": "ESSO",
    "category": "Gas Station",
    "location": "West Vancouver, CAN"
  },
  "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
}
```

### Field Descriptions

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `transaction_id` | string | Unique transaction identifier | "txn_123456" |
| `description` | string | Transaction description/merchant | "ESSO CONVENIENCE 37897" |
| `amount` | number | Transaction amount (negative = expense) | -543.87 |
| `currency_code` | string | Currency code (ISO 4217) | "AED" |
| `posted_date` | string | Date transaction posted | "2025-01-15" |
| `category` | string | Transaction category | "Transport" |
| `type` | string | Transaction type | "debit" / "credit" |

---

## 💻 How to Access Test Data

### Method 1: Run Export Script

We provide a Python script to export all test data:

```bash
# Install dependencies
pip install requests

# Run export script
python export_sample_data.py
```

**Generated Files**:
- `sample_data_full.json` - Complete data with all fields
- `sample_transactions.csv` - All transactions in CSV format
- `sample_data_summary.json` - Summary statistics

### Method 2: Direct API Access

```bash
# 1. Get access token
TOKEN=$(curl -s -X POST https://auth.sandbox.leantech.me/oauth2/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "grant_type=client_credentials" \
  -d "scope=api" | jq -r '.access_token')

# 2. Get transactions
curl -X POST https://sandbox.leantech.me/data/v1/transactions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "entity_id": "d9d3687d-bdfc-4cda-b0ce-c9226158e42a",
    "account_id": "2c6460ae-61d3-4bcb-88ae-a2207c3211d8"
  }' | jq '.'
```

### Method 3: Use MVP Dashboard

Run the sample application to visualize the data:

```bash
pip install -r requirements_mvp.txt
python mvp_app.py
# Visit: http://localhost:5000
```

---

## 📈 Sample Transaction Examples

### Expense Transaction (Transport)
```json
{
  "transaction_id": "txn_001",
  "description": "ESSO CONVENIENCE 37897 WEST VANCOUVE CAN",
  "amount": -543.87,
  "currency_code": "AED",
  "posted_date": "2025-01-15",
  "category": "Transport",
  "type": "debit"
}
```

### Expense Transaction (Tourism)
```json
{
  "transaction_id": "txn_002",
  "description": "ABU DHABI TOURISM AUTHORI DUBAI ARE",
  "amount": -214.94,
  "currency_code": "AED",
  "posted_date": "2025-01-14",
  "category": "Entertainment",
  "type": "debit"
}
```

### Transfer Transaction
```json
{
  "transaction_id": "txn_003",
  "description": "ONLINE BANKING TRANSFER TO - 3XXXXXXXXXXX1 ZAKAT BNK REF NO - BK48522948",
  "amount": -375.65,
  "currency_code": "AED",
  "posted_date": "2025-01-13",
  "category": "Transfer",
  "type": "debit"
}
```

### Education Transaction
```json
{
  "transaction_id": "txn_004",
  "description": "KIDS CARE NURSERY DMCC DUBAI ARE",
  "amount": -607.51,
  "currency_code": "AED",
  "posted_date": "2025-01-12",
  "category": "Education",
  "type": "debit"
}
```

### International Transaction
```json
{
  "transaction_id": "txn_005",
  "description": "EP*ADAPOSTULSPERANTA.R BUCURESTI ROM",
  "amount": -59.27,
  "currency_code": "AED",
  "posted_date": "2025-01-11",
  "category": "Shopping",
  "type": "debit"
}
```

---

## 🧪 Testing Scenarios

### 1. Basic Data Ingestion
- Fetch all accounts
- Get transactions for each account
- Parse transaction fields

### 2. Category Analysis
- Group transactions by category
- Calculate spending per category
- Identify top spending categories

### 3. Time-Series Analysis
- Aggregate transactions by month
- Track spending trends over time
- Compare income vs expenses

### 4. Merchant Analysis
- Extract merchant names from descriptions
- Group by merchant
- Identify frequent merchants

### 5. Currency Handling
- Handle multi-currency transactions
- Currency conversion (if needed)
- Total calculations per currency

---

## 📊 Data Statistics

### Sample Account (Current Account)

| Metric | Value |
|--------|-------|
| Total Transactions | ~249 |
| Date Range | Multiple months |
| Total Expenses | ~450,000 AED |
| Total Income | ~1,400,000 AED |
| Unique Categories | 10+ |
| Average Transaction | ~1,800 AED |
| International Transactions | ~15% |

### Category Distribution (Approximate)

| Category | Transaction Count | Percentage |
|----------|------------------|------------|
| Transfer | 80 | 32% |
| Shopping | 60 | 24% |
| Food & Dining | 45 | 18% |
| Transport | 30 | 12% |
| Bills & Utilities | 20 | 8% |
| Others | 14 | 6% |

---

## 🔍 Data Quality

### ✅ Strengths
- Real-world transaction patterns
- Diverse merchant names
- Multiple categories
- International transactions
- Continuous date coverage

### ⚠️ Limitations
- Sandbox test data (not real customer data)
- Some fields may have null values
- Category assignment may vary
- Date range limited to recent months

---

## 💡 Use Cases for Testing

### 1. **Data Ingestion Pipeline**
Test your ability to:
- Connect to Lean API
- Authenticate properly
- Fetch transaction data
- Handle pagination (if applicable)
- Store data in your database

### 2. **Transaction Categorization**
Test your ability to:
- Parse merchant names
- Map to your category taxonomy
- Handle uncategorized transactions
- Validate category accuracy

### 3. **Analytics & Reporting**
Test your ability to:
- Calculate spending by category
- Generate monthly reports
- Identify spending patterns
- Create visualizations

### 4. **Error Handling**
Test your ability to:
- Handle API errors
- Retry failed requests
- Manage token expiration
- Handle missing fields

---

## 📞 Support

### Documentation
- [Lean API Reference](LEAN_API_REFERENCE.md)
- [Manual Testing Guide](MANUAL_TEST_GUIDE_CORRECTED.md)
- [MVP Application](README_MVP.md)

### Sample Code
- [Export Script](export_sample_data.py)
- [Test Script](test_api_quick.sh)
- [MVP Application](mvp_app.py)

### Contact
If you need:
- Custom test data
- Extended date ranges
- Specific transaction patterns
- Additional categories

Please reach out to your Lean API contact.

---

**Last Updated**: 2025-10-07
**Version**: 1.0
**Status**: ✅ Ready for Testing
