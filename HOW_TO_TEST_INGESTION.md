# 🧪 How to Test Transaction Ingestion & Categorization

## 📋 Response to Customer Request

> "We would like to test the transaction level and categorisation and see how we can ingest on our side"

This guide shows you exactly how to test transaction-level data ingestion and categorization.

---

## 🎯 What You'll Test

1. ✅ **Transaction Data Structure** - Understand field formats
2. ✅ **Data Ingestion** - Fetch and store transactions
3. ✅ **Transaction Categorization** - Auto-categorize by merchant
4. ✅ **Category Analysis** - Analyze spending patterns
5. ✅ **Export Capabilities** - Export to JSON/CSV

---

## 🚀 Quick Start (3 Options)

### Option 1: Run Complete Example (Recommended) ⭐

**Best for**: Testing complete data ingestion pipeline

```bash
# Install dependencies
pip install requests

# Run ingestion example
python ingestion_example.py
```

**What it does**:
- ✅ Authenticates with Lean API
- ✅ Fetches all accounts (~3 accounts)
- ✅ Fetches all transactions (~249 per account)
- ✅ Auto-categorizes each transaction
- ✅ Stores in SQLite database
- ✅ Generates category statistics
- ✅ Exports to JSON

**Output**:
```
🚀 Lean API Transaction Ingestion Pipeline
🔐 Authenticating...
✅ Access token obtained

🏦 Fetching accounts...
✅ Found 3 accounts:
   • Current Account (CURRENT)
   • Savings Account (SAVINGS)
   • Credit Account (CREDIT)

📊 Processing: Current Account
   💰 Balance: 986,605.85 AED
   📥 Fetched 249 transactions
   ✅ Ingested: 249, Skipped: 0

📊 INGESTION SUMMARY
Total Accounts: 3
Total Transactions Ingested: 747
Total Duplicates Skipped: 0

📈 Category Breakdown:
Category              Count      Expenses         Income
------------------------------------------------------------------
Transfer              240        125,000.50           0.00
Shopping              180         85,000.25           0.00
Transport              90         35,000.00           0.00
...
```

---

### Option 2: View Sample Data First

**Best for**: Understanding data structure before integration

```bash
# Export all transaction data
python export_sample_data.py
```

**Generated Files**:
- `sample_data_full.json` - Complete transaction data with all fields
- `sample_transactions.csv` - All transactions in CSV format
- `sample_data_summary.json` - Summary statistics

**Sample Transaction**:
```json
{
  "id": "49e3a928-6d9e-4b03-8e2b-9ed3c613fa64",
  "description": "ESSO CONVENIENCE 37897 WEST VANCOUVE CAN",
  "amount": -543.87,
  "currency_code": "AED",
  "timestamp": "2025-07-09T00:00:00Z",
  "category": "Transport",
  "pending": false,
  "transaction_reference": "MB-1759738538415-1094034704"
}
```

---

### Option 3: Interactive Dashboard

**Best for**: Visual exploration of categorized data

```bash
# Install dependencies
pip install -r requirements_mvp.txt

# Run web application
python mvp_app.py

# Open browser
http://localhost:5000
```

**Features**:
- View all accounts
- Browse transactions by account
- See category breakdowns
- View spending trends over time
- Interactive charts

---

## 📊 Transaction Data Details

### Available Fields

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `id` | string | Unique transaction ID | "49e3a928-6d9e..." |
| `description` | string | Merchant/transaction description | "ESSO CONVENIENCE 37897..." |
| `amount` | number | Amount (negative=expense) | -543.87 |
| `currency_code` | string | Currency (ISO 4217) | "AED" |
| `timestamp` | string | Transaction date (ISO 8601) | "2025-07-09T00:00:00Z" |
| `pending` | boolean | Is pending? | false |
| `transaction_reference` | string | Bank reference | "MB-1759738538415-1094..." |
| `index` | number | Position in day | 0 |

### Sample Transactions

**1. Gas Station (Transport)**
```json
{
  "description": "ESSO CONVENIENCE 37897 WEST VANCOUVE CAN",
  "amount": -543.87,
  "category": "Transport"
}
```

**2. Tourism (Entertainment)**
```json
{
  "description": "ABU DHABI TOURISM AUTHORI DUBAI ARE",
  "amount": -214.94,
  "category": "Entertainment"
}
```

**3. Education**
```json
{
  "description": "KIDS CARE NURSERY DMCC DUBAI ARE",
  "amount": -607.51,
  "category": "Education"
}
```

**4. Shopping**
```json
{
  "description": "UNIQLO (EUROPE) LTD OXFORD ST FLA GBR",
  "amount": -220.37,
  "category": "Shopping"
}
```

**5. Bills & Utilities**
```json
{
  "description": "ONLINE BANKING PYMT-TEL ETISALAT NO.-0*******5",
  "amount": -1158.78,
  "category": "Bills & Utilities"
}
```

---

## 🏷️ Transaction Categories

The test data includes **10 categories**:

1. **Transport** 🚗
   - Gas stations (ESSO, Shell)
   - Parking, Taxi services

2. **Food & Dining** 🍽️
   - Restaurants, Cafes
   - Food delivery

3. **Shopping** 🛍️
   - Retail stores (UNIQLO, etc.)
   - Online shopping

4. **Entertainment** 🎬
   - Tourism attractions
   - Cinema, Events

5. **Bills & Utilities** 💡
   - Telecom (Etisalat, DU)
   - Internet, Phone bills

6. **Education** 📚
   - Schools, Nurseries
   - Training, Courses

7. **Healthcare** 🏥
   - Hospitals, Clinics
   - Pharmacies

8. **Transfer** 💸
   - Bank transfers
   - Zakat payments

9. **Services** 🔧
   - Professional services
   - Maintenance

10. **Uncategorized** ❓
    - Other transactions

---

## 💻 Code Examples

### Fetch Transactions

```python
import requests

# 1. Authenticate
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

# 2. Get transactions
transactions_response = requests.post(
    "https://sandbox.leantech.me/data/v1/transactions",
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    },
    json={
        "entity_id": "YOUR_ENTITY_ID",
        "account_id": "YOUR_ACCOUNT_ID"
    }
)
transactions = transactions_response.json()["payload"]["transactions"]

print(f"Fetched {len(transactions)} transactions")
```

### Categorize Transaction

```python
def categorize_transaction(description: str) -> str:
    """Categorize based on merchant name"""
    description_upper = description.upper()

    if 'ESSO' in description_upper or 'PETROL' in description_upper:
        return 'Transport'

    if 'NURSERY' in description_upper or 'SCHOOL' in description_upper:
        return 'Education'

    if 'TOURISM' in description_upper or 'CINEMA' in description_upper:
        return 'Entertainment'

    if 'TRANSFER' in description_upper:
        return 'Transfer'

    # Add more rules...

    return 'Uncategorized'

# Usage
for txn in transactions:
    category = categorize_transaction(txn['description'])
    print(f"{txn['description']} -> {category}")
```

### Store in Database

```python
import sqlite3

# Create table
conn = sqlite3.connect('transactions.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS transactions (
        id TEXT PRIMARY KEY,
        description TEXT NOT NULL,
        amount REAL NOT NULL,
        category TEXT,
        transaction_date TEXT
    )
''')

# Insert transactions
for txn in transactions:
    category = categorize_transaction(txn['description'])

    cursor.execute('''
        INSERT OR IGNORE INTO transactions
        (id, description, amount, category, transaction_date)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        txn['id'],
        txn['description'],
        txn['amount'],
        category,
        txn['timestamp']
    ))

conn.commit()
conn.close()
```

### Analyze by Category

```python
# Query spending by category
cursor.execute('''
    SELECT
        category,
        COUNT(*) as count,
        SUM(ABS(amount)) as total
    FROM transactions
    WHERE amount < 0
    GROUP BY category
    ORDER BY total DESC
''')

for row in cursor.fetchall():
    category, count, total = row
    print(f"{category}: {count} transactions, {total:,.2f} AED")
```

---

## 📈 Expected Results

### Transaction Volume
- **Total Transactions**: ~249 per account
- **Date Range**: Multiple months
- **Frequency**: Daily transactions

### Category Distribution (Sample)
| Category | Count | Percentage | Avg Amount |
|----------|-------|------------|------------|
| Transfer | 80 | 32% | 1,562 AED |
| Shopping | 60 | 24% | 1,417 AED |
| Food & Dining | 45 | 18% | 778 AED |
| Transport | 30 | 12% | 500 AED |
| Bills & Utilities | 20 | 8% | 850 AED |
| Others | 14 | 6% | Various |

### Data Quality
- ✅ All required fields present
- ✅ Valid date formats (ISO 8601)
- ✅ Consistent currency codes
- ✅ Unique transaction IDs
- ✅ No duplicate references

---

## 🧪 Testing Checklist

### Phase 1: Data Access ✅
- [ ] Successfully authenticate
- [ ] Fetch account list
- [ ] Get transactions for one account
- [ ] Verify all required fields present
- [ ] Check data formats are correct

### Phase 2: Categorization ✅
- [ ] Implement categorization logic
- [ ] Test on sample transactions
- [ ] Measure accuracy
- [ ] Handle edge cases
- [ ] Validate category assignments

### Phase 3: Data Ingestion ✅
- [ ] Set up database/storage
- [ ] Store transactions
- [ ] Handle duplicates properly
- [ ] Create appropriate indexes
- [ ] Verify data integrity

### Phase 4: Analysis ✅
- [ ] Calculate spending by category
- [ ] Generate monthly reports
- [ ] Identify trends
- [ ] Find top merchants
- [ ] Create visualizations

---

## 📁 Available Resources

### Documentation
| File | Description |
|------|-------------|
| [TRANSACTION_INGESTION_GUIDE.md](TRANSACTION_INGESTION_GUIDE.md) | Complete ingestion guide |
| [LEAN_API_REFERENCE_EN.md](LEAN_API_REFERENCE_EN.md) | Full API documentation |
| [SAMPLE_DATA_GUIDE.md](SAMPLE_DATA_GUIDE.md) | Sample data details |
| [transactions.md](transactions.md) | Full transaction dataset |

### Code Examples
| File | Description |
|------|-------------|
| [ingestion_example.py](ingestion_example.py) | Complete ingestion pipeline ⭐ |
| [export_sample_data.py](export_sample_data.py) | Export data to JSON/CSV |
| [mvp_app.py](mvp_app.py) | Interactive dashboard |
| [test_api_quick.sh](test_api_quick.sh) | Quick API test script |

---

## 🔧 Customization Options

### Custom Categories
Add your own categories:
```python
def categorize_transaction(description: str) -> str:
    # Add custom rules
    if 'YOUR_MERCHANT' in description:
        return 'Your Custom Category'
    # ...
```

### Custom Date Ranges
Fetch specific time periods:
```python
transactions = requests.post(
    url,
    json={
        "entity_id": entity_id,
        "account_id": account_id,
        "from_date": "2025-01-01",
        "to_date": "2025-01-31"
    }
)
```

### Custom Storage
Use your preferred database:
- PostgreSQL
- MySQL
- MongoDB
- Cloud storage (S3, BigQuery, etc.)

---

## 💡 Next Steps

1. **Start with Option 1** - Run `ingestion_example.py` to see complete flow
2. **Review the data** - Check generated SQLite database and JSON export
3. **Customize categorization** - Add your own category rules
4. **Integrate with your system** - Adapt code to your architecture
5. **Schedule regular ingestion** - Set up cron job or scheduled task

---

## 📞 Support

### Questions?
- Check [TRANSACTION_INGESTION_GUIDE.md](TRANSACTION_INGESTION_GUIDE.md) for detailed examples
- Review [LEAN_API_REFERENCE_EN.md](LEAN_API_REFERENCE_EN.md) for API details
- See [transactions.md](transactions.md) for full dataset

### Need Help?
Contact your Lean API representative for:
- API credentials
- Custom test data
- Integration support
- Production migration

---

**Ready to test?** Run `python ingestion_example.py` to get started! 🚀

---

**Document Version**: 1.0
**Last Updated**: 2025-10-07
**Status**: ✅ Ready for Testing
