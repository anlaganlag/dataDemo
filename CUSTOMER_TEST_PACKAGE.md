# 📦 Lean API - Customer Test Package

## 🎯 Quick Start Guide for Testing

Thank you for your interest in testing Lean API transaction data! This package contains everything you need to test transaction-level data ingestion and categorization.

---

## 📊 What's Included

### 1. **Test Account with Historical Data** ✅
- **3 bank accounts** (Current, Savings, Credit)
- **~249 transactions** per account
- **Multiple months** of historical data
- **10+ transaction categories**
- **Real-world transaction patterns**

### 2. **Complete Documentation** 📚
- API reference with examples
- Step-by-step testing guide
- Sample data structure guide
- Integration examples

### 3. **Ready-to-Use Tools** 🛠️
- Data export script (JSON + CSV)
- API testing script
- Sample web application
- Postman collection

---

## 🚀 Three Ways to Test

### Option 1: Export Sample Data (Fastest)
**Best for**: Quick evaluation of data structure

```bash
# Install Python dependencies
pip install requests

# Run export script
python export_sample_data.py
```

**Output**:
- `sample_data_full.json` - Complete transaction data
- `sample_transactions.csv` - All transactions in CSV
- `sample_data_summary.json` - Summary statistics

**Time**: ~1 minute

---

### Option 2: Direct API Integration (Recommended)
**Best for**: Testing your data ingestion pipeline

#### Step 1: Get API Credentials
We'll provide you with:
- `client_id` - Your application ID
- `client_secret` - Your secret key
- `entity_id` - Test user ID

#### Step 2: Authenticate
```bash
curl -X POST https://auth.sandbox.leantech.me/oauth2/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "grant_type=client_credentials" \
  -d "scope=api"
```

#### Step 3: Fetch Transactions
```bash
curl -X POST https://sandbox.leantech.me/data/v1/transactions \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "entity_id": "YOUR_ENTITY_ID",
    "account_id": "YOUR_ACCOUNT_ID"
  }'
```

**Time**: ~5 minutes

---

### Option 3: Interactive Dashboard (Visual)
**Best for**: Exploring data visually before integration

```bash
# Install dependencies
pip install -r requirements_mvp.txt

# Run web application
python mvp_app.py

# Open browser
http://localhost:5000
```

**Features**:
- View all accounts and balances
- Browse transactions by account
- See category breakdowns
- View spending trends
- Export data

**Time**: ~2 minutes

---

## 📋 Sample Transaction Data

### Transaction Structure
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

### Available Categories
- 🚗 **Transport** - Gas stations, parking
- 🍽️ **Food & Dining** - Restaurants, cafes
- 🛍️ **Shopping** - Retail, online shopping
- 🎬 **Entertainment** - Tourism, events
- 💡 **Bills & Utilities** - Phone, internet
- 🔧 **Services** - Professional services
- 📚 **Education** - Schools, courses
- 🏥 **Healthcare** - Medical services
- 💸 **Transfer** - Bank transfers
- ❓ **Uncategorized** - Other

### Sample Merchants
- ESSO Convenience (Gas)
- Abu Dhabi Tourism Authority
- Kids Care Nursery DMCC
- Various restaurants and shops
- International merchants

---

## 🧪 Testing Checklist

### Phase 1: Data Access ✅
- [ ] Authenticate with API
- [ ] Fetch account list
- [ ] Get transactions for one account
- [ ] Handle API responses
- [ ] Parse transaction fields

### Phase 2: Data Ingestion ✅
- [ ] Store transactions in your database
- [ ] Handle incremental updates
- [ ] Manage duplicate transactions
- [ ] Process all accounts
- [ ] Handle errors gracefully

### Phase 3: Categorization ✅
- [ ] Extract merchant names
- [ ] Map categories to your taxonomy
- [ ] Handle uncategorized transactions
- [ ] Validate category accuracy
- [ ] Test edge cases

### Phase 4: Analytics ✅
- [ ] Calculate spending by category
- [ ] Generate monthly reports
- [ ] Track spending trends
- [ ] Compare income vs expenses
- [ ] Create visualizations

---

## 📊 Test Data Statistics

### Account Overview
| Account Type | Balance | Transactions | Date Range |
|--------------|---------|--------------|------------|
| Current | ~986,605 AED | ~249 | Multiple months |
| Savings | Available | Available | Multiple months |
| Credit | Available | Available | Multiple months |

### Transaction Characteristics
- **Total Volume**: ~249 transactions per account
- **Date Coverage**: Multiple months historical
- **Transaction Types**: Debit + Credit
- **Categories**: 10+ categories
- **Currencies**: AED + International
- **Merchants**: 50+ unique merchants

---

## 📚 Documentation Files

All documentation is included in this package:

1. **[LEAN_API_REFERENCE.md](LEAN_API_REFERENCE.md)**
   - Complete API documentation
   - All endpoints with examples
   - Authentication guide

2. **[SAMPLE_DATA_GUIDE.md](SAMPLE_DATA_GUIDE.md)**
   - Detailed data structure
   - Sample transactions
   - Category descriptions

3. **[MANUAL_TEST_GUIDE_CORRECTED.md](MANUAL_TEST_GUIDE_CORRECTED.md)**
   - Step-by-step testing
   - Postman setup
   - Troubleshooting

4. **[README_MVP.md](README_MVP.md)**
   - Sample application guide
   - Code examples
   - Integration patterns

---

## 💻 Code Examples

### Python Example
```python
import requests

# Authenticate
auth_response = requests.post(
    "https://auth.sandbox.leantech.me/oauth2/token",
    headers={"Content-Type": "application/x-www-form-urlencoded"},
    data={
        "client_id": "YOUR_CLIENT_ID",
        "client_secret": "YOUR_CLIENT_SECRET",
        "grant_type": "client_credentials",
        "scope": "api"
    }
)
token = auth_response.json()["access_token"]

# Get transactions
transactions = requests.post(
    "https://sandbox.leantech.me/data/v1/transactions",
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    },
    json={
        "entity_id": "YOUR_ENTITY_ID",
        "account_id": "YOUR_ACCOUNT_ID"
    }
).json()

# Process transactions
for txn in transactions["payload"]["transactions"]:
    print(f"{txn['posted_date']}: {txn['description']} - {txn['amount']} {txn['currency_code']}")
```

### JavaScript Example
```javascript
// Authenticate
const authResponse = await fetch('https://auth.sandbox.leantech.me/oauth2/token', {
  method: 'POST',
  headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({
    client_id: 'YOUR_CLIENT_ID',
    client_secret: 'YOUR_CLIENT_SECRET',
    grant_type: 'client_credentials',
    scope: 'api'
  })
});
const { access_token } = await authResponse.json();

// Get transactions
const response = await fetch('https://sandbox.leantech.me/data/v1/transactions', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${access_token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    entity_id: 'YOUR_ENTITY_ID',
    account_id: 'YOUR_ACCOUNT_ID'
  })
});
const data = await response.json();
console.log(data.payload.transactions);
```

---

## 🔧 Tools Included

### 1. Export Script (`export_sample_data.py`)
Exports all transaction data to JSON and CSV formats

### 2. Test Script (`test_api_quick.sh`)
Automated testing of all API endpoints

### 3. MVP Application (`mvp_app.py`)
Full-featured web application showing integration example

### 4. Postman Collection
Ready-to-import Postman collection with all API calls

---

## ❓ Common Questions

### Q: How much historical data is available?
**A**: The test accounts contain multiple months of transaction history with ~249 transactions per account.

### Q: Can I customize the test data?
**A**: Yes! We can create custom test accounts with specific:
- Date ranges (e.g., 6-12 months)
- Transaction volumes
- Merchant categories
- Transaction patterns

### Q: What categories are included?
**A**: 10+ categories including Transport, Food & Dining, Shopping, Entertainment, Bills, Services, Education, Healthcare, Transfers, and more.

### Q: How do I handle international transactions?
**A**: Transactions include a `currency_code` field. The test data includes both local (AED) and international transactions.

### Q: Can I test with multiple users?
**A**: Yes! We can provide additional test entity IDs with different data patterns.

### Q: What's the API rate limit?
**A**: Sandbox environment has generous rate limits suitable for testing. Contact us for production limits.

---

## 📞 Next Steps

### 1. Choose Your Testing Method
- Quick export for evaluation
- Direct API for integration testing
- Dashboard for visual exploration

### 2. Review Documentation
- Read the API reference
- Check sample data guide
- Review code examples

### 3. Start Testing
- Run the provided scripts
- Test data ingestion
- Validate categorization

### 4. Provide Feedback
Let us know:
- Does the data structure work for you?
- Do you need additional categories?
- Should we adjust date ranges?
- Any integration challenges?

---

## 📧 Contact & Support

### Get API Credentials
Contact your Lean representative to receive:
- `client_id`
- `client_secret`
- `entity_id` for testing

### Technical Support
- Email: [support email]
- Documentation: [docs link]
- Slack: [channel]

### Schedule a Demo
We can walk you through:
- Data structure
- Integration process
- Best practices
- Your specific use cases

---

## 📦 Package Contents

```
lean-test-package/
├── CUSTOMER_TEST_PACKAGE.md          # This file
├── LEAN_API_REFERENCE.md             # Complete API docs
├── SAMPLE_DATA_GUIDE.md              # Data structure guide
├── MANUAL_TEST_GUIDE_CORRECTED.md    # Testing guide
├── README_MVP.md                     # Sample app guide
├── export_sample_data.py             # Data export script
├── test_api_quick.sh                 # API test script
├── mvp_app.py                        # Sample application
├── templates/dashboard.html          # Web UI
└── requirements_mvp.txt              # Dependencies
```

---

**Ready to start testing?** 🚀

Choose your preferred method above and dive in! We're here to help if you need anything.

---

**Package Version**: 1.0
**Last Updated**: 2025-10-07
**Status**: ✅ Ready for Testing
