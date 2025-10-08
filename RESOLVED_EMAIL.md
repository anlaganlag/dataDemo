# Email Update: Issue Resolved

**To:** Melissa Ammar
**CC:** taner.uzelakcil@leantech.me; Ruze Liang; Talga Capri
**Subject:** Re: Data API 401 Issue - RESOLVED

---

Hi Melissa,

Good news! I've resolved the Data API 401 issue on my end. It was a **token scope problem** in my implementation, not a permission configuration issue.

## Root Cause ✅
I was using **Customer-scoped tokens** (`scope=customer.{id}`) for Data API calls, which lack the `data.read` permission. The correct approach is to use **API-scoped tokens** (`scope=api`) for all Data API endpoints.

## What Now Works ✅
All Data API endpoints are functioning correctly with API tokens:

1. ✅ **POST /data/v1/identity** - Successfully retrieving user identity
2. ✅ **POST /data/v1/accounts** - Successfully retrieving account lists
3. ✅ **POST /data/v1/balance** - Successfully retrieving account balances (requires `account_id`)
4. ✅ **POST /data/v1/transactions** - Successfully retrieving transactions (requires `account_id`)

## Test Results
Successfully retrieved complete banking data:
- **Entity**: d9d3687d-bdfc-4cda-b0ce-c9226158e42a
- **Customer**: 42a814c7-5923-44d4-9877-2b79a3352dc6
- **Accounts**: 3 accounts (Current, Savings, Credit)
- **Transactions**: 249 transaction records
- **Balance**: 986,605.85 AED

## Correct Implementation Flow
```
1. Create Customer → Use API token (scope=api)
2. Connect Bank (Lean.connect) → Use Customer token + App ID
3. Retrieve Data APIs → Use API token (scope=api)  ← This was the key!
```

## Apologies
Sorry for the confusion in my previous email. The issue was entirely on my side due to incorrect token usage. Your sandbox environment and permissions are working perfectly.

Thank you for providing excellent documentation and support!

Best regards,
Tangjin Hu
