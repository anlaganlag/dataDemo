#!/usr/bin/env python3
"""
Complete Transaction Ingestion Example
Demonstrates how to ingest and categorize Lean API transaction data
"""

import requests
import sqlite3
from datetime import datetime
from typing import List, Dict, Tuple
import json

# Configuration
AUTH_URL = "https://auth.sandbox.leantech.me"
DATA_URL = "https://sandbox.leantech.me"
CLIENT_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
ENTITY_ID = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"
DB_PATH = "banking_transactions.db"


def categorize_transaction(description: str) -> str:
    """
    Categorize transaction based on merchant name pattern matching

    Args:
        description: Transaction description/merchant name

    Returns:
        Category name
    """
    description_upper = description.upper()

    # Transport category
    if any(keyword in description_upper for keyword in [
        'ESSO', 'SHELL', 'PETROL', 'GAS', 'PARKING', 'TAXI', 'UBER', 'CAREEM'
    ]):
        return 'Transport'

    # Food & Dining
    if any(keyword in description_upper for keyword in [
        'RESTAURANT', 'CAFE', 'STARBUCKS', 'MCDONALD', 'KFC', 'PIZZA', 'FOOD'
    ]):
        return 'Food & Dining'

    # Shopping
    if any(keyword in description_upper for keyword in [
        'UNIQLO', 'ZARA', 'H&M', 'SHOPPING', 'RETAIL', 'STORE', 'MALL'
    ]):
        return 'Shopping'

    # Entertainment & Tourism
    if any(keyword in description_upper for keyword in [
        'TOURISM', 'CINEMA', 'ENTERTAINMENT', 'MUSEUM', 'PARK', 'ATTRACTION'
    ]):
        return 'Entertainment'

    # Bills & Utilities
    if any(keyword in description_upper for keyword in [
        'ETISALAT', 'DU', 'DEWA', 'UTILITY', 'BILL', 'INTERNET', 'PHONE'
    ]):
        return 'Bills & Utilities'

    # Education
    if any(keyword in description_upper for keyword in [
        'SCHOOL', 'NURSERY', 'UNIVERSITY', 'EDUCATION', 'COURSE', 'TRAINING'
    ]):
        return 'Education'

    # Transfers
    if any(keyword in description_upper for keyword in [
        'TRANSFER', 'ZAKAT', 'ONLINE BANKING', 'PAYMENT TO'
    ]):
        return 'Transfer'

    # Healthcare
    if any(keyword in description_upper for keyword in [
        'HOSPITAL', 'CLINIC', 'PHARMACY', 'MEDICAL', 'DOCTOR', 'HEALTH'
    ]):
        return 'Healthcare'

    return 'Uncategorized'


class TransactionIngestion:
    """Handle transaction data ingestion from Lean API"""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self.setup_database()

    def setup_database(self):
        """Create database schema"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Transactions table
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
                index_num INTEGER,
                ingested_at TEXT NOT NULL,
                UNIQUE(account_id, transaction_reference)
            )
        ''')

        # Accounts table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS accounts (
                account_id TEXT PRIMARY KEY,
                account_name TEXT NOT NULL,
                account_type TEXT,
                currency TEXT,
                balance REAL,
                last_updated TEXT
            )
        ''')

        # Create indexes for performance
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_account_date
            ON transactions(account_id, transaction_date)
        ''')

        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_category
            ON transactions(category)
        ''')

        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_amount
            ON transactions(amount)
        ''')

        conn.commit()
        conn.close()
        print("✅ Database initialized")

    def get_access_token(self) -> str:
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

    def fetch_accounts(self, token: str) -> List[Dict]:
        """Fetch all accounts from Lean API"""
        response = requests.post(
            f"{DATA_URL}/data/v1/accounts",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={"entity_id": ENTITY_ID}
        )
        response.raise_for_status()
        return response.json()["payload"]["accounts"]

    def fetch_transactions(self, token: str, account_id: str) -> List[Dict]:
        """Fetch transactions for an account"""
        response = requests.post(
            f"{DATA_URL}/data/v1/transactions",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "entity_id": ENTITY_ID,
                "account_id": account_id
            }
        )
        response.raise_for_status()
        return response.json()["payload"]["transactions"]

    def fetch_balance(self, token: str, account_id: str) -> Dict:
        """Fetch balance for an account"""
        response = requests.post(
            f"{DATA_URL}/data/v1/balance",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "entity_id": ENTITY_ID,
                "account_id": account_id
            }
        )
        response.raise_for_status()
        return response.json()["payload"]

    def save_account(self, account: Dict, balance: float = None):
        """Save account information to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT OR REPLACE INTO accounts
            (account_id, account_name, account_type, currency, balance, last_updated)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            account['account_id'],
            account['name'],
            account['account_type'],
            account.get('currency', 'AED'),
            balance,
            datetime.utcnow().isoformat()
        ))

        conn.commit()
        conn.close()

    def ingest_transactions(self, account_id: str, transactions: List[Dict]) -> Tuple[int, int]:
        """
        Ingest transactions into database

        Returns:
            Tuple of (ingested_count, skipped_count)
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        ingested_count = 0
        skipped_count = 0

        for txn in transactions:
            try:
                category = categorize_transaction(txn['description'])

                cursor.execute('''
                    INSERT OR IGNORE INTO transactions
                    (id, account_id, description, amount, currency_code,
                     transaction_date, category, pending, transaction_reference,
                     index_num, ingested_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
                    txn.get('index', 0),
                    datetime.utcnow().isoformat()
                ))

                if cursor.rowcount > 0:
                    ingested_count += 1
                else:
                    skipped_count += 1

            except Exception as e:
                print(f"   ⚠️  Error ingesting transaction {txn.get('id')}: {e}")
                skipped_count += 1

        conn.commit()
        conn.close()

        return ingested_count, skipped_count

    def get_category_stats(self, account_id: str = None) -> List[Dict]:
        """Get spending statistics by category"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        if account_id:
            query = '''
                SELECT
                    category,
                    COUNT(*) as transaction_count,
                    SUM(CASE WHEN amount < 0 THEN ABS(amount) ELSE 0 END) as total_expenses,
                    SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) as total_income,
                    AVG(CASE WHEN amount < 0 THEN ABS(amount) ELSE NULL END) as avg_expense
                FROM transactions
                WHERE account_id = ?
                GROUP BY category
                ORDER BY total_expenses DESC
            '''
            cursor.execute(query, (account_id,))
        else:
            query = '''
                SELECT
                    category,
                    COUNT(*) as transaction_count,
                    SUM(CASE WHEN amount < 0 THEN ABS(amount) ELSE 0 END) as total_expenses,
                    SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) as total_income,
                    AVG(CASE WHEN amount < 0 THEN ABS(amount) ELSE NULL END) as avg_expense
                FROM transactions
                GROUP BY category
                ORDER BY total_expenses DESC
            '''
            cursor.execute(query)

        columns = ['category', 'transaction_count', 'total_expenses', 'total_income', 'avg_expense']
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]

        conn.close()
        return results

    def export_to_json(self, output_file: str = "transactions_export.json"):
        """Export all data to JSON file"""
        conn = sqlite3.connect(self.db_path)

        # Get accounts
        accounts_df = conn.execute("SELECT * FROM accounts").fetchall()
        accounts_columns = ['account_id', 'account_name', 'account_type', 'currency', 'balance', 'last_updated']
        accounts = [dict(zip(accounts_columns, row)) for row in accounts_df]

        # Get transactions
        transactions_df = conn.execute("SELECT * FROM transactions").fetchall()
        transactions_columns = ['id', 'account_id', 'description', 'amount', 'currency_code',
                                'transaction_date', 'category', 'pending', 'transaction_reference',
                                'index_num', 'ingested_at']
        transactions = [dict(zip(transactions_columns, row)) for row in transactions_df]

        conn.close()

        # Create export structure
        export_data = {
            "export_date": datetime.utcnow().isoformat(),
            "accounts": accounts,
            "transactions": transactions,
            "summary": {
                "total_accounts": len(accounts),
                "total_transactions": len(transactions)
            }
        }

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)

        print(f"✅ Data exported to {output_file}")


def main():
    """Main ingestion pipeline"""
    print("="*70)
    print("🚀 Lean API Transaction Ingestion Pipeline")
    print("="*70)

    # Initialize
    ingestion = TransactionIngestion(DB_PATH)

    # Authenticate
    print("\n🔐 Step 1: Authenticating...")
    token = ingestion.get_access_token()
    print("✅ Access token obtained")

    # Fetch accounts
    print("\n🏦 Step 2: Fetching accounts...")
    accounts = ingestion.fetch_accounts(token)
    print(f"✅ Found {len(accounts)} accounts:")
    for acc in accounts:
        print(f"   • {acc['name']} ({acc['account_type']})")

    # Ingest data for each account
    print("\n💾 Step 3: Ingesting transactions...")
    total_ingested = 0
    total_skipped = 0

    for account in accounts:
        account_id = account['account_id']
        account_name = account['name']

        print(f"\n📊 Processing: {account_name}")

        # Fetch balance
        try:
            balance_data = ingestion.fetch_balance(token, account_id)
            balance = balance_data.get('balance', 0)
            ingestion.save_account(account, balance)
            print(f"   💰 Balance: {balance:,.2f} {balance_data.get('currency_code', 'AED')}")
        except Exception as e:
            print(f"   ⚠️  Could not fetch balance: {e}")
            ingestion.save_account(account)

        # Fetch transactions
        try:
            transactions = ingestion.fetch_transactions(token, account_id)
            print(f"   📥 Fetched {len(transactions)} transactions")

            # Ingest
            ingested, skipped = ingestion.ingest_transactions(account_id, transactions)
            total_ingested += ingested
            total_skipped += skipped
            print(f"   ✅ Ingested: {ingested}, Skipped (duplicates): {skipped}")

        except Exception as e:
            print(f"   ❌ Error: {e}")

    # Show summary
    print("\n" + "="*70)
    print("📊 INGESTION SUMMARY")
    print("="*70)
    print(f"Total Accounts: {len(accounts)}")
    print(f"Total Transactions Ingested: {total_ingested}")
    print(f"Total Duplicates Skipped: {total_skipped}")

    # Category analysis
    print("\n📈 Category Breakdown:")
    print("-"*70)
    stats = ingestion.get_category_stats()

    print(f"{'Category':<20} {'Count':<10} {'Expenses':<15} {'Income':<15}")
    print("-"*70)
    for stat in stats:
        print(f"{stat['category']:<20} {stat['transaction_count']:<10} "
              f"{stat['total_expenses']:>12,.2f}   {stat['total_income']:>12,.2f}")
    print("="*70)

    # Export data
    print("\n💾 Exporting data to JSON...")
    ingestion.export_to_json("lean_transactions_export.json")

    print("\n✅ Pipeline completed successfully!")
    print(f"\n📁 Data saved to: {DB_PATH}")
    print(f"📄 JSON export: lean_transactions_export.json")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
