# Lean API Integration - Quick Start Guide

## 📦 Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## 🚀 Running the API

```bash
# Start the FastAPI server
uvicorn app.main:app --reload

# Server will start at: http://localhost:8000
# API Documentation: http://localhost:8000/docs
```

## 🧪 Testing

```bash
# Run integration test
python test_integration.py
```

## 📡 API Endpoints

### 1. Get Customer Accounts
```bash
GET /api/accounts/{customer_id}
```

### 2. Get Transactions
```bash
GET /api/transactions/{customer_id}?account_id=xxx&from_date=2024-01-01&to_date=2024-12-31

Parameters:
- customer_id (required): Customer ID
- account_id (optional): Filter by account
- from_date (optional): Start date (YYYY-MM-DD)
- to_date (optional): End date (YYYY-MM-DD)
- save_to_db (optional): Save to database (default: true)
```

### 3. Get Account Balance
```bash
GET /api/balance/{customer_id}/{account_id}
```

### 4. Webhook Endpoint
```bash
POST /api/webhooks/lean

# This endpoint receives events from Lean
# Configure in Lean portal: https://dev.leantech.me
```

### 5. Get Saved Transactions
```bash
GET /api/db/transactions?customer_id=xxx&limit=100
```

## 🔑 Environment Variables

Your `.env` file is configured with:
- ✅ Lean App ID
- ✅ Client Secret
- ✅ API URLs (Sandbox)
- ✅ Webhook URL
- ✅ Database (SQLite)

## 📝 Next Steps

1. **Create Test Customer in Lean Portal**
   - Visit: https://dev.leantech.me
   - Login with: tangjin.hu@mal.ai
   - Create a test customer or use sandbox data

2. **Test API Integration**
   ```bash
   # Example: Get transactions
   curl http://localhost:8000/api/transactions/YOUR_CUSTOMER_ID
   ```

3. **Configure Production Webhook**
   - Replace webhook URL in `.env` when deploying
   - Current: https://hookb.in/G90DJjEzW2UE2xPP2BKa (test only)
   - Production: https://yourdomain.com/api/webhooks/lean

4. **Database**
   - SQLite database will be created automatically: `lean_data.db`
   - Tables: `transactions`, `webhook_events`

## 🔧 Troubleshooting

**Authentication Errors:**
- Verify credentials in `.env`
- Check token expiry (auto-refreshes every hour)

**API Errors:**
- Check Lean API status: https://status.leantech.me
- Review logs in console
- Check customer_id is valid

**Webhook Not Receiving:**
- Ensure webhook URL is publicly accessible
- Use ngrok for local testing: `ngrok http 8000`
- Update webhook URL in Lean portal

## 📚 Documentation

- Lean API Docs: https://docs.leantech.me
- Developer Portal: https://dev.leantech.me
- FastAPI Docs: http://localhost:8000/docs
