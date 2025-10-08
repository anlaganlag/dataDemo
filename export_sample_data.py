"""
Export sample transaction data for customer testing
Creates JSON and CSV files with categorized transaction data
"""

import requests
import json
import csv
from datetime import datetime

# Configuration
AUTH_URL = "https://auth.sandbox.leantech.me"
DATA_URL = "https://sandbox.leantech.me"
CLIENT_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
ENTITY_ID = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"


def get_access_token():
    """Get access token"""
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


def api_request(token, endpoint, data):
    """Make authenticated API request"""
    response = requests.post(
        f"{DATA_URL}{endpoint}",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        },
        json=data
    )
    response.raise_for_status()
    return response.json()


def export_data():
    """Export all account data"""
    print("🔐 Getting access token...")
    token = get_access_token()
    print("✅ Token obtained\n")

    # Get identity
    print("👤 Fetching user identity...")
    identity = api_request(token, "/data/v1/identity", {"entity_id": ENTITY_ID})
    print(f"✅ User: {identity['payload']['full_name']}\n")

    # Get accounts
    print("🏦 Fetching accounts...")
    accounts_result = api_request(token, "/data/v1/accounts", {"entity_id": ENTITY_ID})
    accounts = accounts_result.get("payload", {}).get("accounts", [])
    print(f"✅ Found {len(accounts)} accounts\n")

    all_data = {
        "entity_id": ENTITY_ID,
        "user_info": identity["payload"],
        "accounts": [],
        "export_date": datetime.now().isoformat(),
        "total_transactions": 0
    }

    all_transactions = []

    # For each account, get balance and transactions
    for account in accounts:
        account_id = account["account_id"]
        account_name = account["name"]
        print(f"📊 Processing: {account_name} ({account_id})")

        # Get balance
        try:
            balance = api_request(
                token,
                "/data/v1/balance",
                {"entity_id": ENTITY_ID, "account_id": account_id}
            )
            account["balance"] = balance["payload"]["balance"]
            account["currency_code"] = balance["payload"]["currency_code"]
        except:
            account["balance"] = 0
            account["currency_code"] = "AED"

        # Get transactions
        try:
            transactions = api_request(
                token,
                "/data/v1/transactions",
                {"entity_id": ENTITY_ID, "account_id": account_id}
            )
            account["transactions"] = transactions["payload"]["transactions"]
            transaction_count = len(account["transactions"])
            print(f"   ✅ {transaction_count} transactions")

            # Add account info to each transaction for CSV export
            for txn in account["transactions"]:
                txn["account_id"] = account_id
                txn["account_name"] = account_name
                all_transactions.append(txn)

        except Exception as e:
            print(f"   ❌ Error: {e}")
            account["transactions"] = []

        all_data["accounts"].append(account)
        all_data["total_transactions"] += len(account["transactions"])

    print(f"\n📊 Total transactions: {all_data['total_transactions']}")

    # Export to JSON
    print("\n💾 Exporting to JSON...")
    with open("sample_data_full.json", "w", encoding="utf-8") as f:
        json.dump(all_data, f, indent=2, ensure_ascii=False)
    print("✅ Saved: sample_data_full.json")

    # Export transactions to CSV
    print("\n💾 Exporting transactions to CSV...")
    if all_transactions:
        csv_fields = [
            "account_name", "account_id", "transaction_id",
            "description", "amount", "currency_code",
            "posted_date", "category", "type"
        ]

        with open("sample_transactions.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=csv_fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(all_transactions)

        print("✅ Saved: sample_transactions.csv")

    # Create summary
    print("\n📝 Creating summary...")
    summary = {
        "entity_id": ENTITY_ID,
        "user_name": identity["payload"]["full_name"],
        "total_accounts": len(accounts),
        "total_transactions": all_data["total_transactions"],
        "accounts_summary": [
            {
                "name": acc["name"],
                "type": acc["account_type"],
                "balance": acc.get("balance", 0),
                "currency": acc.get("currency_code", "AED"),
                "transaction_count": len(acc.get("transactions", []))
            }
            for acc in all_data["accounts"]
        ],
        "export_date": all_data["export_date"]
    }

    with open("sample_data_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print("✅ Saved: sample_data_summary.json")

    # Print summary
    print("\n" + "="*60)
    print("📊 EXPORT SUMMARY")
    print("="*60)
    print(f"User: {summary['user_name']}")
    print(f"Accounts: {summary['total_accounts']}")
    print(f"Total Transactions: {summary['total_transactions']}")
    print("\nAccounts:")
    for acc in summary['accounts_summary']:
        print(f"  • {acc['name']}: {acc['balance']} {acc['currency']} ({acc['transaction_count']} txns)")
    print("="*60)

    print("\n✅ Export completed successfully!")
    print("\nGenerated files:")
    print("  1. sample_data_full.json - Complete data with all transactions")
    print("  2. sample_transactions.csv - All transactions in CSV format")
    print("  3. sample_data_summary.json - Summary statistics")


if __name__ == "__main__":
    try:
        export_data()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
