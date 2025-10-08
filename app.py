"""
Lean API Testing Platform
极简命令行风格 | 暗色模式 | 完整API调试工具
"""

from flask import Flask, render_template, jsonify, request, Response
import requests
import json
import csv
from datetime import datetime, timedelta
from io import StringIO
import os

app = Flask(__name__)

# ============ Configuration ============
AUTH_URL = os.getenv("LEAN_AUTH_URL", "https://auth.sandbox.leantech.me")
DATA_URL = os.getenv("LEAN_DATA_URL", "https://sandbox.leantech.me")
CLIENT_ID = os.getenv("LEAN_CLIENT_ID", "826e0733-718b-473a-a563-fa5b7965604b")
CLIENT_SECRET = os.getenv("LEAN_CLIENT_SECRET", "38323665303733332d373138622d3437")
DEFAULT_ENTITY_ID = os.getenv("LEAN_ENTITY_ID", "8acb1229-7fc0-4ef2-8c76-e45b990b2bff")

# Token cache
_token_cache = {"token": None, "expires_at": None}


# ============ Helper Functions ============

def get_access_token():
    """Get or refresh OAuth access token"""
    now = datetime.now()

    if _token_cache["token"] and _token_cache["expires_at"] and now < _token_cache["expires_at"]:
        return _token_cache["token"]

    response = requests.post(
        f"{AUTH_URL}/oauth2/token",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "grant_type": "client_credentials",
            "scope": "api"
        },
        timeout=30
    )
    response.raise_for_status()

    token_data = response.json()
    _token_cache["token"] = token_data["access_token"]
    _token_cache["expires_at"] = now + timedelta(seconds=token_data.get("expires_in", 3600) - 300)

    return _token_cache["token"]


def format_response(success, data=None, error=None, request_info=None):
    """Standard response format"""
    response = {
        "success": success,
        "timestamp": datetime.now().isoformat(),
    }

    if request_info:
        response["request"] = request_info

    if success:
        response["data"] = data
    else:
        response["error"] = error

    return response


# ============ Web Pages ============

@app.route('/')
def index():
    """Main testing dashboard"""
    return render_template('test_dashboard.html',
                          default_entity_id=DEFAULT_ENTITY_ID,
                          auth_url=AUTH_URL,
                          data_url=DATA_URL)


@app.route('/docs')
def docs():
    """API documentation page"""
    return render_template('api_docs.html',
                          auth_url=AUTH_URL,
                          data_url=DATA_URL)


# ============ Test Endpoints ============

@app.route('/api/test/auth', methods=['GET'])
def test_auth():
    """Test OAuth2 Authentication"""
    try:
        start_time = datetime.now()

        response = requests.post(
            f"{AUTH_URL}/oauth2/token",
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            data={
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "grant_type": "client_credentials",
                "scope": "api"
            },
            timeout=30
        )

        elapsed = (datetime.now() - start_time).total_seconds()

        if response.status_code == 200:
            token_data = response.json()
            return jsonify(format_response(
                success=True,
                data={
                    "access_token": token_data["access_token"][:50] + "...",
                    "token_type": token_data.get("token_type"),
                    "expires_in": token_data.get("expires_in"),
                    "scope": token_data.get("scope"),
                    "full_response": token_data
                },
                request_info={
                    "url": f"{AUTH_URL}/oauth2/token",
                    "method": "POST",
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            ))
        else:
            return jsonify(format_response(
                success=False,
                error=response.text,
                request_info={
                    "url": f"{AUTH_URL}/oauth2/token",
                    "method": "POST",
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            )), response.status_code

    except Exception as e:
        return jsonify(format_response(
            success=False,
            error=str(e)
        )), 500


@app.route('/api/test/identity', methods=['GET'])
def test_identity():
    """Test Identity API"""
    try:
        entity_id = request.args.get('entity_id', DEFAULT_ENTITY_ID)

        start_time = datetime.now()
        token = get_access_token()

        response = requests.post(
            f"{DATA_URL}/data/v1/identity",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={"entity_id": entity_id},
            timeout=30
        )

        elapsed = (datetime.now() - start_time).total_seconds()

        if response.status_code == 200:
            return jsonify(format_response(
                success=True,
                data=response.json(),
                request_info={
                    "url": f"{DATA_URL}/data/v1/identity",
                    "method": "POST",
                    "params": {"entity_id": entity_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            ))
        else:
            return jsonify(format_response(
                success=False,
                error=response.text,
                request_info={
                    "url": f"{DATA_URL}/data/v1/identity",
                    "method": "POST",
                    "params": {"entity_id": entity_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            )), response.status_code

    except Exception as e:
        return jsonify(format_response(
            success=False,
            error=str(e)
        )), 500


@app.route('/api/test/accounts', methods=['GET'])
def test_accounts():
    """Test Accounts API"""
    try:
        entity_id = request.args.get('entity_id', DEFAULT_ENTITY_ID)

        start_time = datetime.now()
        token = get_access_token()

        response = requests.post(
            f"{DATA_URL}/data/v1/accounts",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={"entity_id": entity_id},
            timeout=30
        )

        elapsed = (datetime.now() - start_time).total_seconds()

        if response.status_code == 200:
            return jsonify(format_response(
                success=True,
                data=response.json(),
                request_info={
                    "url": f"{DATA_URL}/data/v1/accounts",
                    "method": "POST",
                    "params": {"entity_id": entity_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            ))
        else:
            return jsonify(format_response(
                success=False,
                error=response.text,
                request_info={
                    "url": f"{DATA_URL}/data/v1/accounts",
                    "method": "POST",
                    "params": {"entity_id": entity_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            )), response.status_code

    except Exception as e:
        return jsonify(format_response(
            success=False,
            error=str(e)
        )), 500


@app.route('/api/test/balance', methods=['GET'])
def test_balance():
    """Test Balance API"""
    try:
        entity_id = request.args.get('entity_id', DEFAULT_ENTITY_ID)
        account_id = request.args.get('account_id')

        if not account_id:
            return jsonify(format_response(
                success=False,
                error="account_id is required"
            )), 400

        start_time = datetime.now()
        token = get_access_token()

        response = requests.post(
            f"{DATA_URL}/data/v1/balance",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "entity_id": entity_id,
                "account_id": account_id
            },
            timeout=30
        )

        elapsed = (datetime.now() - start_time).total_seconds()

        if response.status_code == 200:
            return jsonify(format_response(
                success=True,
                data=response.json(),
                request_info={
                    "url": f"{DATA_URL}/data/v1/balance",
                    "method": "POST",
                    "params": {"entity_id": entity_id, "account_id": account_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            ))
        else:
            return jsonify(format_response(
                success=False,
                error=response.text,
                request_info={
                    "url": f"{DATA_URL}/data/v1/balance",
                    "method": "POST",
                    "params": {"entity_id": entity_id, "account_id": account_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            )), response.status_code

    except Exception as e:
        return jsonify(format_response(
            success=False,
            error=str(e)
        )), 500


@app.route('/api/test/transactions', methods=['GET'])
def test_transactions():
    """Test Transactions API"""
    try:
        entity_id = request.args.get('entity_id', DEFAULT_ENTITY_ID)
        account_id = request.args.get('account_id')

        if not account_id:
            return jsonify(format_response(
                success=False,
                error="account_id is required"
            )), 400

        start_time = datetime.now()
        token = get_access_token()

        response = requests.post(
            f"{DATA_URL}/data/v1/transactions",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            },
            json={
                "entity_id": entity_id,
                "account_id": account_id
            },
            timeout=30
        )

        elapsed = (datetime.now() - start_time).total_seconds()

        if response.status_code == 200:
            return jsonify(format_response(
                success=True,
                data=response.json(),
                request_info={
                    "url": f"{DATA_URL}/data/v1/transactions",
                    "method": "POST",
                    "params": {"entity_id": entity_id, "account_id": account_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            ))
        else:
            return jsonify(format_response(
                success=False,
                error=response.text,
                request_info={
                    "url": f"{DATA_URL}/data/v1/transactions",
                    "method": "POST",
                    "params": {"entity_id": entity_id, "account_id": account_id},
                    "response_time": f"{elapsed:.2f}s",
                    "status_code": response.status_code
                }
            )), response.status_code

    except Exception as e:
        return jsonify(format_response(
            success=False,
            error=str(e)
        )), 500


@app.route('/api/test/all', methods=['GET'])
def test_all():
    """Test all APIs in sequence"""
    try:
        entity_id = request.args.get('entity_id', DEFAULT_ENTITY_ID)
        results = {}

        # Test Auth
        try:
            auth_result = test_auth()
            results['auth'] = json.loads(auth_result[0].data) if isinstance(auth_result, tuple) else json.loads(auth_result.data)
        except Exception as e:
            results['auth'] = {"success": False, "error": str(e)}

        # Test Identity
        try:
            identity_result = test_identity()
            results['identity'] = json.loads(identity_result[0].data) if isinstance(identity_result, tuple) else json.loads(identity_result.data)
        except Exception as e:
            results['identity'] = {"success": False, "error": str(e)}

        # Test Accounts
        try:
            accounts_result = test_accounts()
            results['accounts'] = json.loads(accounts_result[0].data) if isinstance(accounts_result, tuple) else json.loads(accounts_result.data)

            # If accounts successful, test balance and transactions for first account
            if results['accounts'].get('success'):
                accounts = results['accounts'].get('data', {}).get('payload', {}).get('accounts', [])
                if accounts:
                    first_account_id = accounts[0].get('account_id')

                    # Test Balance
                    try:
                        with app.test_request_context(f'/?entity_id={entity_id}&account_id={first_account_id}'):
                            balance_result = test_balance()
                            results['balance'] = json.loads(balance_result[0].data) if isinstance(balance_result, tuple) else json.loads(balance_result.data)
                    except Exception as e:
                        results['balance'] = {"success": False, "error": str(e)}

                    # Test Transactions
                    try:
                        with app.test_request_context(f'/?entity_id={entity_id}&account_id={first_account_id}'):
                            transactions_result = test_transactions()
                            results['transactions'] = json.loads(transactions_result[0].data) if isinstance(transactions_result, tuple) else json.loads(transactions_result.data)
                    except Exception as e:
                        results['transactions'] = {"success": False, "error": str(e)}
        except Exception as e:
            results['accounts'] = {"success": False, "error": str(e)}

        return jsonify(format_response(
            success=True,
            data=results
        ))

    except Exception as e:
        return jsonify(format_response(
            success=False,
            error=str(e)
        )), 500


# ============ Download Endpoints ============

@app.route('/api/download/<endpoint>/json', methods=['GET'])
def download_json(endpoint):
    """Download API response as JSON"""
    try:
        entity_id = request.args.get('entity_id', DEFAULT_ENTITY_ID)
        account_id = request.args.get('account_id')

        # Map endpoint to test function
        test_functions = {
            'auth': test_auth,
            'identity': test_identity,
            'accounts': test_accounts,
            'balance': test_balance,
            'transactions': test_transactions
        }

        if endpoint not in test_functions:
            return jsonify({"error": "Invalid endpoint"}), 400

        # Build query string
        query = f'?entity_id={entity_id}'
        if account_id and endpoint in ['balance', 'transactions']:
            query += f'&account_id={account_id}'

        # Execute test
        with app.test_request_context(query):
            result = test_functions[endpoint]()
            result_data = json.loads(result[0].data) if isinstance(result, tuple) else json.loads(result.data)

        # Create JSON file
        json_str = json.dumps(result_data, indent=2, ensure_ascii=False)

        return Response(
            json_str,
            mimetype='application/json',
            headers={
                'Content-Disposition': f'attachment; filename=lean_{endpoint}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
            }
        )

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/download/<endpoint>/csv', methods=['GET'])
def download_csv(endpoint):
    """Download API response as CSV"""
    try:
        entity_id = request.args.get('entity_id', DEFAULT_ENTITY_ID)
        account_id = request.args.get('account_id')

        # Build query string
        query = f'?entity_id={entity_id}'
        if account_id and endpoint in ['balance', 'transactions']:
            query += f'&account_id={account_id}'

        # Get data based on endpoint
        if endpoint == 'transactions':
            with app.test_request_context(query):
                result = test_transactions()
                result_data = json.loads(result[0].data) if isinstance(result, tuple) else json.loads(result.data)

            if not result_data.get('success'):
                return jsonify({"error": "Failed to fetch data"}), 500

            transactions = result_data.get('data', {}).get('payload', {}).get('transactions', [])

            output = StringIO()
            writer = csv.writer(output)

            # Write header
            writer.writerow(['ID', 'Date', 'Description', 'Amount', 'Currency', 'Pending', 'Reference'])

            # Write data
            for txn in transactions:
                writer.writerow([
                    txn.get('id', ''),
                    txn.get('timestamp', '').split('T')[0],
                    txn.get('description', ''),
                    txn.get('amount', 0),
                    txn.get('currency_code', 'AED'),
                    txn.get('pending', False),
                    txn.get('transaction_reference', '')
                ])

            output.seek(0)
            return Response(
                output.getvalue(),
                mimetype='text/csv',
                headers={
                    'Content-Disposition': f'attachment; filename=lean_transactions_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
                }
            )

        elif endpoint == 'accounts':
            with app.test_request_context(query):
                result = test_accounts()
                result_data = json.loads(result[0].data) if isinstance(result, tuple) else json.loads(result.data)

            if not result_data.get('success'):
                return jsonify({"error": "Failed to fetch data"}), 500

            accounts = result_data.get('data', {}).get('payload', {}).get('accounts', [])

            output = StringIO()
            writer = csv.writer(output)

            # Write header
            writer.writerow(['Account ID', 'Name', 'Type', 'Currency', 'IBAN', 'Account Number'])

            # Write data
            for acc in accounts:
                writer.writerow([
                    acc.get('account_id', ''),
                    acc.get('name', ''),
                    acc.get('type', ''),
                    acc.get('currency_code', 'AED'),
                    acc.get('iban', ''),
                    acc.get('account_number', '')
                ])

            output.seek(0)
            return Response(
                output.getvalue(),
                mimetype='text/csv',
                headers={
                    'Content-Disposition': f'attachment; filename=lean_accounts_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
                }
            )

        else:
            return jsonify({"error": "CSV export not supported for this endpoint"}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ============ Health Check ============

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "environment": "sandbox" if "sandbox" in DATA_URL else "production"
    })


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
