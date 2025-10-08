# 📥 Transaction Data Ingestion & Categorization Testing Guide

## 🎯 Overview

This guide helps you test transaction-level data ingestion and categorization from Lean API. It covers data structure, categorization logic, and integration patterns.

---

## 📊 Transaction Data Structure

### Complete Transaction Object

```json
{
  "id": "49e3a928-6d9e-4b03-8e2b-9ed3c613fa64",
  "description": "ESSO CONVENIENCE 37897 WEST VANCOUVE CAN",
  "amount": -543.87,
  "currency_code": "AED",
  "index": 0,
  "pending": false,
  "timestamp": "2025-07-09T00:00:00Z",
  "insights": null,
  "running_balance": null,
  "transaction_reference": "MB-1759738538415-1094034704",
  "value_timestamp": null,
  "transaction_timestamp": null
}
```

### Field Descriptions

| Field | Type | Description | Example | Required |
|-------|------|-------------|---------|----------|
| `id` | string | Unique transaction ID | "49e3a928-6d9e-4b03..." | ✅ |
| `description` | string | Merchant/transaction description | "ESSO CONVENIENCE 37897..." | ✅ |
| `amount` | number | Amount (negative = debit, positive = credit) | -543.87 | ✅ |
| `currency_code` | string | ISO 4217 currency code | "AED" | ✅ |
| `index` | number | Transaction position in day | 0 | ✅ |
| `pending` | boolean | Is transaction pending? | false | ✅ |
| `timestamp` | string | Transaction date (ISO 8601) | "2025-07-09T00:00:00Z" | ✅ |
| `insights` | object/null | Additional insights | null | ❌ |
| `running_balance` | number/null | Balance after transaction | null | ❌ |
| `transaction_reference` | string | Bank reference number | "MB-1759738538415-1094..." | ✅ |
| `value_timestamp` | string/null | Value date | null | ❌ |
| `transaction_timestamp` | string/null | Processing timestamp | null | ❌ |

---

## 🏷️ Transaction Categorization

### Approach 1: Rule-Based Categorization

Use merchant name patterns to categorize transactions:

```python
def categorize_transaction(description: str) -> str:
    """Categorize transaction based on merchant name"""
    description_upper = description.upper()

    # Transport
    if any(keyword in description_upper for keyword in ['ESSO', 'SHELL', 'PETROL', 'GAS', 'PARKING']):
        return 'Transport'

    # Food & Dining
    if any(keyword in description_upper for keyword in ['RESTAURANT', 'CAFE', 'STARBUCKS', 'MCDONALD']):
        return 'Food & Dining'

    # Shopping
    if any(keyword in description_upper for keyword in ['UNIQLO', 'ZARA', 'H&M', 'SHOPPING', 'RETAIL']):
        return 'Shopping'

    # Entertainment & Tourism
    if any(keyword in description_upper for keyword in ['TOURISM', 'CINEMA', 'ENTERTAINMENT', 'MUSEUM']):
        return 'Entertainment'

    # Bills & Utilities
    if any(keyword in description_upper for keyword in ['ETISALAT', 'DU', 'DEWA', 'UTILITY', 'BILL']):
        return 'Bills & Utilities'

    # Education
    if any(keyword in description_upper for keyword in ['SCHOOL', 'NURSERY', 'UNIVERSITY', 'EDUCATION']):
        return 'Education'

    # Transfers
    if any(keyword in description_upper for keyword in ['TRANSFER', 'ZAKAT', 'ONLINE BANKING']):
        return 'Transfer'

    # Healthcare
    if any(keyword in description_upper for keyword in ['HOSPITAL', 'CLINIC', 'PHARMACY', 'MEDICAL']):
        return 'Healthcare'

    return 'Uncategorized'
```

### Approach 2: Machine Learning Categorization

Use ML models for more accurate categorization:

```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pandas as pd

def train_categorization_model(transactions_df):
    """Train ML model for transaction categorization"""

    # Prepare training data
    X = transactions_df['description']
    y = transactions_df['category']  # Assuming you have labeled data

    # Vectorize text
    vectorizer = TfidfVectorizer(max_features=1000)
    X_vectorized = vectorizer.fit_transform(X)

    # Train model
    model = MultinomialNB()
    model.fit(X_vectorized, y)

    return model, vectorizer

def predict_category(description, model, vectorizer):
    """Predict transaction category"""
    X = vectorizer.transform([description])
    return model.predict(X)[0]
```

---

## 📥 Data Ingestion Patterns

### Pattern 1: Batch Ingestion

Ingest all transactions at once:

```python
import requests
from typing import List, Dict
import sqlite3
from datetime import datetime

class TransactionIngestion:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.setup_database()

    def setup_database(self):
        """Create transactions table"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id TEXT PRIMARY KEY,
                account_id TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                currency_code TEXT NOT NULL,
                transaction_date TEXT NOT NULL,
                category TEXT,
                pending BOOLEAN,
                transaction_reference TEXT,
                ingested_at TEXT NOT NULL,
                UNIQUE(account_id, transaction_reference)
            )
        ''')

        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_account_date
            ON transactions(account_id, transaction_date)
        ''')

        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_category
            ON transactions(category)
        ''')

        conn.commit()
        conn.close()

    def fetch_transactions(self, token: str, entity_id: str, account_id: str) -> List[Dict]:
        """Fetch transactions from Lean API"""
        response = requests.post(
            "https://sandbox.leantech.me/data/v1/transactions",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "entity_id": entity_id,
                "account_id": account_id
            }
        )
        response.raise_for_status()
        return response.json()["payload"]["transactions"]

    def categorize_transaction(self, description: str) -> str:
        """Categorize transaction"""
        # Use your categorization logic here
        return categorize_transaction(description)

    def ingest_transactions(self, account_id: str, transactions: List[Dict]):
        """Ingest transactions into database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        ingested_count = 0
        skipped_count = 0

        for txn in transactions:
            try:
                category = self.categorize_transaction(txn['description'])

                cursor.execute('''
                    INSERT OR IGNORE INTO transactions
                    (id, account_id, description, amount, currency_code,
                     transaction_date, category, pending, transaction_reference, ingested_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    txn['id'],
                    account_id,
                    txn['description'],
                    txn['amount'],
                    txn['currency_code'],
                    txn['timestamp'],
                    category,
                    txn['pending'],
                    txn['transaction_reference'],
                    datetime.utcnow().isoformat()
                ))

                if cursor.rowcount > 0:
                    ingested_count += 1
                else:
                    skipped_count += 1

            except Exception as e:
                print(f"Error ingesting transaction {txn.get('id')}: {e}")

        conn.commit()
        conn.close()

        return ingested_count, skipped_count

# Usage
ingestion = TransactionIngestion('banking_data.db')

# Fetch and ingest
transactions = ingestion.fetch_transactions(token, entity_id, account_id)
ingested, skipped = ingestion.ingest_transactions(account_id, transactions)

print(f"Ingested: {ingested}, Skipped: {skipped}")
```

### Pattern 2: Incremental Ingestion

Only fetch new transactions since last ingestion:

```python
class IncrementalIngestion(TransactionIngestion):
    def get_last_transaction_date(self, account_id: str) -> str:
        """Get date of most recent transaction"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT MAX(transaction_date)
            FROM transactions
            WHERE account_id = ?
        ''', (account_id,))

        result = cursor.fetchone()
        conn.close()

        return result[0] if result[0] else "2000-01-01"

    def fetch_new_transactions(self, token: str, entity_id: str,
                               account_id: str) -> List[Dict]:
        """Fetch only new transactions"""
        last_date = self.get_last_transaction_date(account_id)

        response = requests.post(
            "https://sandbox.leantech.me/data/v1/transactions",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "entity_id": entity_id,
                "account_id": account_id,
                "from_date": last_date
            }
        )
        response.raise_for_status()

        all_transactions = response.json()["payload"]["transactions"]

        # Filter out already ingested transactions
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id FROM transactions WHERE account_id = ?
        ''', (account_id,))

        existing_ids = set(row[0] for row in cursor.fetchall())
        conn.close()

        new_transactions = [
            txn for txn in all_transactions
            if txn['id'] not in existing_ids
        ]

        return new_transactions

# Usage
ingestion = IncrementalIngestion('banking_data.db')
new_transactions = ingestion.fetch_new_transactions(token, entity_id, account_id)
ingested, skipped = ingestion.ingest_transactions(account_id, new_transactions)
```

---

## 📊 Category Analysis Examples

### Example 1: Spending by Category

```python
def analyze_spending_by_category(db_path: str, account_id: str):
    """Analyze spending by category"""
    conn = sqlite3.connect(db_path)

    query = '''
        SELECT
            category,
            COUNT(*) as transaction_count,
            SUM(ABS(amount)) as total_amount,
            AVG(ABS(amount)) as avg_amount
        FROM transactions
        WHERE account_id = ? AND amount < 0
        GROUP BY category
        ORDER BY total_amount DESC
    '''

    df = pd.read_sql_query(query, conn, params=(account_id,))
    conn.close()

    return df

# Usage
spending = analyze_spending_by_category('banking_data.db', account_id)
print(spending)
```

**Output**:
```
         category  transaction_count  total_amount  avg_amount
0        Transfer                 80      125000.50    1562.51
1        Shopping                 60       85000.25    1416.67
2  Food & Dining                 45       35000.00     777.78
3       Transport                 30       15000.75     500.03
```

### Example 2: Monthly Spending Trends

```python
def analyze_monthly_trends(db_path: str, account_id: str):
    """Analyze monthly spending trends"""
    conn = sqlite3.connect(db_path)

    query = '''
        SELECT
            strftime('%Y-%m', transaction_date) as month,
            category,
            SUM(CASE WHEN amount < 0 THEN ABS(amount) ELSE 0 END) as expenses,
            SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) as income
        FROM transactions
        WHERE account_id = ?
        GROUP BY month, category
        ORDER BY month DESC, expenses DESC
    '''

    df = pd.read_sql_query(query, conn, params=(account_id,))
    conn.close()

    return df
```

### Example 3: Merchant Analysis

```python
def extract_merchant_name(description: str) -> str:
    """Extract merchant name from description"""
    # Remove common suffixes
    merchant = description.split(' - ')[0]

    # Remove location info
    for country in ['ARE', 'GBR', 'USA', 'CAN', 'ROM']:
        if country in merchant:
            merchant = merchant.split(country)[0].strip()

    return merchant.strip()

def analyze_top_merchants(db_path: str, account_id: str, limit: int = 10):
    """Analyze top merchants by spending"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT description, amount, category
        FROM transactions
        WHERE account_id = ? AND amount < 0
        ORDER BY ABS(amount) DESC
    ''', (account_id,))

    transactions = cursor.fetchall()
    conn.close()

    merchant_spending = {}
    for desc, amount, category in transactions:
        merchant = extract_merchant_name(desc)
        if merchant not in merchant_spending:
            merchant_spending[merchant] = {
                'total': 0,
                'count': 0,
                'category': category
            }
        merchant_spending[merchant]['total'] += abs(amount)
        merchant_spending[merchant]['count'] += 1

    # Sort by total spending
    top_merchants = sorted(
        merchant_spending.items(),
        key=lambda x: x[1]['total'],
        reverse=True
    )[:limit]

    return top_merchants
```

---

## 🧪 Testing Scenarios

### Test 1: Basic Data Ingestion

```python
def test_basic_ingestion():
    """Test basic transaction ingestion"""
    ingestion = TransactionIngestion('test.db')

    # Mock transaction data
    mock_transactions = [
        {
            "id": "test-1",
            "description": "ESSO CONVENIENCE",
            "amount": -100.00,
            "currency_code": "AED",
            "timestamp": "2025-01-15T00:00:00Z",
            "pending": False,
            "transaction_reference": "REF-001"
        }
    ]

    ingested, skipped = ingestion.ingest_transactions("acc-1", mock_transactions)

    assert ingested == 1
    assert skipped == 0
    print("✅ Basic ingestion test passed")

test_basic_ingestion()
```

### Test 2: Duplicate Handling

```python
def test_duplicate_handling():
    """Test that duplicates are properly handled"""
    ingestion = TransactionIngestion('test.db')

    transaction = {
        "id": "test-2",
        "description": "Test Merchant",
        "amount": -50.00,
        "currency_code": "AED",
        "timestamp": "2025-01-15T00:00:00Z",
        "pending": False,
        "transaction_reference": "REF-002"
    }

    # First ingestion
    ingested1, skipped1 = ingestion.ingest_transactions("acc-1", [transaction])

    # Second ingestion (should skip duplicate)
    ingested2, skipped2 = ingestion.ingest_transactions("acc-1", [transaction])

    assert ingested1 == 1
    assert skipped2 == 1
    print("✅ Duplicate handling test passed")

test_duplicate_handling()
```

### Test 3: Categorization Accuracy

```python
def test_categorization():
    """Test transaction categorization"""
    test_cases = [
        ("ESSO CONVENIENCE 37897", "Transport"),
        ("KIDS CARE NURSERY DMCC", "Education"),
        ("UNIQLO (EUROPE) LTD", "Shopping"),
        ("ABU DHABI TOURISM AUTHORI", "Entertainment"),
        ("ONLINE BANKING TRANSFER", "Transfer"),
        ("ETISALAT BILL PAYMENT", "Bills & Utilities"),
    ]

    for description, expected_category in test_cases:
        predicted = categorize_transaction(description)
        assert predicted == expected_category, \
            f"Failed: {description} -> {predicted} (expected {expected_category})"

    print("✅ Categorization test passed")

test_categorization()
```

---

## 📈 Data Quality Checks

### Check 1: Missing Required Fields

```python
def validate_transaction_data(transactions: List[Dict]) -> Dict:
    """Validate transaction data quality"""
    required_fields = ['id', 'description', 'amount', 'currency_code', 'timestamp']

    validation_results = {
        'total_transactions': len(transactions),
        'missing_fields': [],
        'invalid_amounts': [],
        'invalid_dates': [],
        'valid_count': 0
    }

    for i, txn in enumerate(transactions):
        # Check required fields
        missing = [field for field in required_fields if field not in txn or txn[field] is None]
        if missing:
            validation_results['missing_fields'].append({
                'index': i,
                'id': txn.get('id'),
                'missing': missing
            })
            continue

        # Validate amount
        if not isinstance(txn['amount'], (int, float)):
            validation_results['invalid_amounts'].append({
                'index': i,
                'id': txn['id'],
                'amount': txn['amount']
            })
            continue

        # Validate date format
        try:
            datetime.fromisoformat(txn['timestamp'].replace('Z', '+00:00'))
        except:
            validation_results['invalid_dates'].append({
                'index': i,
                'id': txn['id'],
                'timestamp': txn['timestamp']
            })
            continue

        validation_results['valid_count'] += 1

    return validation_results

# Usage
validation = validate_transaction_data(transactions)
print(f"Valid transactions: {validation['valid_count']}/{validation['total_transactions']}")
```

### Check 2: Amount Distribution

```python
def analyze_amount_distribution(transactions: List[Dict]):
    """Analyze transaction amount distribution"""
    amounts = [abs(txn['amount']) for txn in transactions]

    return {
        'min': min(amounts),
        'max': max(amounts),
        'mean': sum(amounts) / len(amounts),
        'median': sorted(amounts)[len(amounts) // 2],
        'total': sum(amounts)
    }
```

---

## 🔄 Complete Integration Example

```python
#!/usr/bin/env python3
"""
Complete transaction ingestion pipeline
"""

import requests
import sqlite3
from datetime import datetime
from typing import List, Dict

# Configuration
AUTH_URL = "https://auth.sandbox.leantech.me"
DATA_URL = "https://sandbox.leantech.me"
CLIENT_ID = "your_client_id"
CLIENT_SECRET = "your_client_secret"
ENTITY_ID = "your_entity_id"
DB_PATH = "banking_data.db"

def main():
    print("🚀 Starting transaction ingestion pipeline...")

    # Step 1: Initialize ingestion
    print("\n📊 Step 1: Initializing database...")
    ingestion = TransactionIngestion(DB_PATH)
    print("✅ Database initialized")

    # Step 2: Authenticate
    print("\n🔐 Step 2: Authenticating...")
    token = get_access_token()
    print("✅ Access token obtained")

    # Step 3: Get accounts
    print("\n🏦 Step 3: Fetching accounts...")
    accounts = get_accounts(token, ENTITY_ID)
    print(f"✅ Found {len(accounts)} accounts")

    # Step 4: Ingest transactions for each account
    total_ingested = 0
    total_skipped = 0

    for account in accounts:
        account_id = account['account_id']
        account_name = account['name']

        print(f"\n💳 Processing: {account_name}")

        # Fetch transactions
        transactions = ingestion.fetch_transactions(token, ENTITY_ID, account_id)
        print(f"   📥 Fetched {len(transactions)} transactions")

        # Validate data
        validation = validate_transaction_data(transactions)
        print(f"   ✅ Valid: {validation['valid_count']}/{validation['total_transactions']}")

        # Ingest transactions
        ingested, skipped = ingestion.ingest_transactions(account_id, transactions)
        total_ingested += ingested
        total_skipped += skipped
        print(f"   💾 Ingested: {ingested}, Skipped: {skipped}")

    # Step 5: Generate summary
    print("\n" + "="*60)
    print("📊 INGESTION SUMMARY")
    print("="*60)
    print(f"Total Accounts: {len(accounts)}")
    print(f"Total Ingested: {total_ingested}")
    print(f"Total Skipped: {total_skipped}")
    print("="*60)

    # Step 6: Run analysis
    print("\n📈 Running category analysis...")
    spending = analyze_spending_by_category(DB_PATH, accounts[0]['account_id'])
    print(spending)

    print("\n✅ Pipeline completed successfully!")

def get_access_token():
    """Get OAuth access token"""
    response = requests.post(
        f"{AUTH_URL}/oauth2/token",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "grant_type": "client_credentials",
            "scope": "api"
        }
    )
    response.raise_for_status()
    return response.json()["access_token"]

def get_accounts(token: str, entity_id: str) -> List[Dict]:
    """Get all accounts"""
    response = requests.post(
        f"{DATA_URL}/data/v1/accounts",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        json={"entity_id": entity_id}
    )
    response.raise_for_status()
    return response.json()["payload"]["accounts"]

if __name__ == "__main__":
    main()
```

---

## 📚 Next Steps

1. **Review Sample Data**
   - Check [transactions.md](transactions.md) for full transaction dataset
   - Understand data structure and fields

2. **Test Categorization**
   - Run categorization logic on sample data
   - Measure accuracy
   - Refine rules or train ML model

3. **Set Up Database**
   - Create appropriate schema
   - Add indexes for performance
   - Set up backup strategy

4. **Implement Ingestion**
   - Choose batch vs incremental approach
   - Handle errors gracefully
   - Add monitoring and logging

5. **Build Analytics**
   - Create spending reports
   - Track trends over time
   - Identify insights

---

## 📞 Support

- **Full transaction data**: See [transactions.md](transactions.md)
- **API documentation**: See [LEAN_API_REFERENCE_EN.md](LEAN_API_REFERENCE_EN.md)
- **Sample application**: See [mvp_app.py](mvp_app.py)
- **Export script**: See [export_sample_data.py](export_sample_data.py)

---

**Document Version**: 1.0
**Last Updated**: 2025-10-07
**Status**: ✅ Ready for Testing
