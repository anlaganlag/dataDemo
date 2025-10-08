"""
Lean Banking Data - 消费分析 MVP 应用
Simple Flask application for transaction analysis with auto-categorization
"""

from flask import Flask, render_template, jsonify
import requests
from datetime import datetime, timedelta
from collections import defaultdict
import os

app = Flask(__name__)


def categorize_transaction(description: str) -> str:
    """
    Automatically categorize transaction based on merchant name pattern matching

    Args:
        description: Transaction description/merchant name

    Returns:
        Category name
    """
    if not description:
        return "Uncategorized"

    description_upper = description.upper()

    # Transport category
    if any(keyword in description_upper for keyword in [
        'ESSO', 'SHELL', 'PETROL', 'GAS', 'FUEL', 'PARKING', 'TAXI', 'UBER', 'CAREEM', 'METRO'
    ]):
        return 'Transport'

    # Food & Dining
    if any(keyword in description_upper for keyword in [
        'RESTAURANT', 'CAFE', 'COFFEE', 'STARBUCKS', 'MCDONALD', 'KFC', 'PIZZA',
        'FOOD', 'BURGER', 'DINING', 'BAKERY', 'BISTRO'
    ]):
        return 'Food & Dining'

    # Shopping
    if any(keyword in description_upper for keyword in [
        'UNIQLO', 'ZARA', 'H&M', 'SHOPPING', 'RETAIL', 'STORE', 'MALL', 'CARREFOUR',
        'LULU', 'BOUTIQUE', 'FASHION', 'OUTLET'
    ]):
        return 'Shopping'

    # Entertainment & Tourism
    if any(keyword in description_upper for keyword in [
        'TOURISM', 'CINEMA', 'ENTERTAINMENT', 'MUSEUM', 'PARK', 'ATTRACTION',
        'MOVIE', 'THEATRE', 'HOTEL', 'RESORT'
    ]):
        return 'Entertainment'

    # Bills & Utilities
    if any(keyword in description_upper for keyword in [
        'ETISALAT', 'DU', 'DEWA', 'UTILITY', 'BILL', 'INTERNET', 'PHONE',
        'ELECTRICITY', 'WATER', 'TELECOM'
    ]):
        return 'Bills & Utilities'

    # Education
    if any(keyword in description_upper for keyword in [
        'SCHOOL', 'NURSERY', 'UNIVERSITY', 'EDUCATION', 'COURSE', 'TRAINING',
        'ACADEMY', 'TUITION', 'COLLEGE'
    ]):
        return 'Education'

    # Transfers & Banking
    if any(keyword in description_upper for keyword in [
        'TRANSFER', 'ZAKAT', 'ONLINE BANKING', 'PAYMENT TO', 'PYMT', 'BNK REF'
    ]):
        return 'Transfer'

    # Healthcare
    if any(keyword in description_upper for keyword in [
        'HOSPITAL', 'CLINIC', 'PHARMACY', 'MEDICAL', 'DOCTOR', 'HEALTH',
        'DENTAL', 'CARE'
    ]):
        return 'Healthcare'

    # Groceries
    if any(keyword in description_upper for keyword in [
        'SUPERMARKET', 'GROCERY', 'MARKET', 'VEGETABLES', 'FRUITS'
    ]):
        return 'Groceries'

    return 'Uncategorized'

# Configuration
AUTH_URL = "https://auth.sandbox.leantech.me"
DATA_URL = "https://sandbox.leantech.me"
CLIENT_ID = "826e0733-718b-473a-a563-fa5b7965604b"
CLIENT_SECRET = "38323665303733332d373138622d3437"
ENTITY_ID = "d9d3687d-bdfc-4cda-b0ce-c9226158e42a"

# Cache for access token
_token_cache = {"token": None, "expires_at": None}


def get_access_token():
    """Get or refresh access token"""
    now = datetime.now()

    # Return cached token if still valid
    if _token_cache["token"] and _token_cache["expires_at"] and now < _token_cache["expires_at"]:
        return _token_cache["token"]

    # Request new token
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

    token_data = response.json()
    _token_cache["token"] = token_data["access_token"]
    _token_cache["expires_at"] = now + timedelta(seconds=token_data.get("expires_in", 3600) - 300)

    return _token_cache["token"]


def api_request(endpoint, data):
    """Make authenticated API request"""
    token = get_access_token()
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


@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')


@app.route('/api/identity')
def get_identity():
    """Get user identity"""
    try:
        result = api_request("/data/v1/identity", {"entity_id": ENTITY_ID})
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/accounts')
def get_accounts():
    """Get all accounts with balances"""
    try:
        # Get accounts
        accounts_result = api_request("/data/v1/accounts", {"entity_id": ENTITY_ID})
        accounts = accounts_result.get("payload", {}).get("accounts", [])

        # Get balance for each account
        accounts_with_balance = []
        for account in accounts:
            try:
                balance_result = api_request(
                    "/data/v1/balance",
                    {
                        "entity_id": ENTITY_ID,
                        "account_id": account["account_id"]
                    }
                )
                account["balance"] = balance_result.get("payload", {}).get("balance", 0)
                account["currency_code"] = balance_result.get("payload", {}).get("currency_code", "AED")
            except:
                account["balance"] = 0
                account["currency_code"] = "AED"

            accounts_with_balance.append(account)

        return jsonify({"accounts": accounts_with_balance})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/transactions/<account_id>')
def get_transactions(account_id):
    """Get transactions for specific account"""
    try:
        result = api_request(
            "/data/v1/transactions",
            {
                "entity_id": ENTITY_ID,
                "account_id": account_id
            }
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/analysis/<account_id>')
def get_analysis(account_id):
    """Get transaction analysis for account"""
    try:
        # Get transactions
        result = api_request(
            "/data/v1/transactions",
            {
                "entity_id": ENTITY_ID,
                "account_id": account_id
            }
        )

        transactions = result.get("payload", {}).get("transactions", [])

        # Analyze transactions
        analysis = {
            "total_count": len(transactions),
            "total_income": 0,
            "total_expense": 0,
            "by_category": defaultdict(lambda: {"count": 0, "amount": 0}),
            "by_month": defaultdict(lambda: {"income": 0, "expense": 0}),
            "top_expenses": [],
            "recent_transactions": []
        }

        for txn in transactions:
            amount = float(txn.get("amount", 0))
            description = txn.get("description", "")

            # Auto-categorize transaction
            category = categorize_transaction(description)

            # Add category to transaction object
            txn["category"] = category

            # Use timestamp if posted_date not available
            posted_date = txn.get("posted_date") or txn.get("timestamp", "")
            if posted_date:
                # Extract date part if it's ISO format
                posted_date = posted_date.split("T")[0]

            # Income vs Expense
            if amount > 0:
                analysis["total_income"] += amount
            else:
                analysis["total_expense"] += abs(amount)

            # By category
            analysis["by_category"][category]["count"] += 1
            analysis["by_category"][category]["amount"] += abs(amount)

            # By month
            if posted_date:
                try:
                    month = datetime.strptime(posted_date, "%Y-%m-%d").strftime("%Y-%m")
                    if amount > 0:
                        analysis["by_month"][month]["income"] += amount
                    else:
                        analysis["by_month"][month]["expense"] += abs(amount)
                except:
                    pass

        # Convert defaultdict to regular dict
        analysis["by_category"] = dict(analysis["by_category"])
        analysis["by_month"] = dict(sorted(analysis["by_month"].items()))

        # Top 10 expenses
        expenses = [txn for txn in transactions if float(txn.get("amount", 0)) < 0]
        analysis["top_expenses"] = sorted(
            expenses,
            key=lambda x: abs(float(x.get("amount", 0))),
            reverse=True
        )[:10]

        # Recent 20 transactions
        analysis["recent_transactions"] = transactions[:20]

        return jsonify(analysis)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
