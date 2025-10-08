# Support Email to Lean

**To**: support@leantech.me
**Subject**: Sandbox App Data Access 401 Error - App ID 826e0733-718b-473a-a563-fa5b7965604b

---

Hi Lean Support Team,

I successfully integrated the Lean SDK and can connect banks, but all Data API calls return 401 Unauthorized.

## App Details
- **App ID**: 826e0733-718b-473a-a563-fa5b7965604b
- **Environment**: Sandbox (sandbox.leantech.me)

## What Works ✅
1. **OAuth Token Generation**: Both `scope=api` and `scope=customer.{id}` work
2. **Customer Creation**: `POST /customers/v1` returns 200 with customer_id
3. **Lean.connect() SDK**: Successfully connects banks, returns SUCCESS
4. **Entity Creation**: Entity ID `8acb1229-7fc0-4ef2-8c76-e45b990b2bff` created

## What Doesn't Work ❌ (All return 401)
1. `GET /entities/v1` with Bearer token
2. `POST /data/v1/identity` with lean-app-token header
3. `POST /data/v1/accounts` with lean-app-token header
4. `POST /data/v1/balance` with lean-app-token header
5. `GET /transactions/v1/list` with Bearer token

## Technical Details
- Tokens are valid and not expired
- Tested immediately after entity creation
- Followed exact API documentation format
- Network connectivity verified
- Proxy issues resolved (trust_env=False)

## Request
Could you please:
1. **Enable data access permissions** for this sandbox App?
2. Confirm which permissions/scopes are needed?
3. Advise if additional configuration steps are required?

I have complete backend integration ready and just need data API access to be enabled.

## Test Credentials Used
- Customer ID: c5f10924-7300-462e-9376-566c83c8710f
- Entity ID: 8acb1229-7fc0-4ef2-8c76-e45b990b2bff
- Bank: LEANMB1_SAU (Lean Mock Bank)

Thank you for your help!

---

**Attachments**:
- OAuth token payload (showing correct scopes)
- Lean.connect() success callback
- 401 error responses from Data APIs
