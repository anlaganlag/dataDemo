# Email to Lean Support

---

**To**: support@leantech.me  
**Subject**: SDK Integration Issue - React Error #40 in Sandbox Mode

---

Hello Lean Support Team,

I'm integrating the Lean Link SDK in sandbox mode and encountering a **React Error #40** when calling `Lean.connect()`.

## Environment

- **App ID**: `826e0733-718b-473a-a563-fa5b7965604b`
- **Mode**: Sandbox
- **Platform**: Windows 10, localhost development
- **SDK Version**: Latest from CDN (`https://cdn.leantech.me/link/sdk/web/v2/stable/lean-sdk.js`)
- **Browser**: Chrome/Firefox (latest)

## Backend Integration Status ✅

All backend API calls are working correctly:

```bash
✅ Customer creation: POST /customers/v1
✅ OAuth token generation: customer-scoped access token
✅ Permissions configured: ["identity", "accounts", "balance", "transactions"]
✅ API endpoints tested: All returning 200 OK
```

**Sample Customer ID**: `74303c23-c2bb-4d30-a946-19dd8a5761da`

## Frontend Issue ❌

The SDK loads successfully, but `Lean.connect()` throws:

```
Uncaught Error: Minified React error #40
Error: Target container is not a DOM element
```

### Current SDK Configuration

```javascript
// Configuration obtained from backend
const config = {
    app_id: "826e0733-718b-473a-a563-fa5b7965604b",
    access_token: "eyJraWQiOiJlMjY0N2Ni...",  // Customer-scoped OAuth token
    customer_id: "74303c23-c2bb-4d30-a946-19dd8a5761da",
    permissions: ["identity", "accounts", "balance", "transactions"],
    sandbox: true
};

// SDK call
Lean.connect({
    app_token: config.app_id,        // Using app_id as app_token
    access_token: config.access_token,
    customer_id: config.customer_id,
    permissions: config.permissions,
    sandbox: config.sandbox,
    callback: 'handleLeanCallback',
    exit: 'handleLeanExit'
});
```

### What I've Tried

1. ✅ Verified DOM is ready (using `window.addEventListener('load', ...)`)
2. ✅ Confirmed SDK loads successfully (`typeof Lean === 'object'`)
3. ✅ Tested with both function callbacks and string callback names
4. ✅ Added all necessary CORS headers
5. ✅ Tested with CSP policies allowing Lean domains
6. ❌ Still getting React Error #40

### Console Logs

```
✅ Lean SDK loaded successfully
✅ Config obtained from backend
✅ Customer ID: 74303c23-c2bb-4d30-a946-19dd8a5761da

❌ Error when calling Lean.connect():
   "Minified React error #40: Target container is not a DOM element"
   
Additional errors:
   GET https://link.sandbox.leantech.me/limits/v1/entity [401]
   GET https://link.sandbox.leantech.me/link/v1/application [401]
```

## Questions

1. **App Token vs Access Token**:
   - Should I use the **App ID** as `app_token`?
   - Or should I obtain a different **App Token** from the dashboard?
   - Official docs show `app_token`, but what format should it be?

2. **401 Errors**:
   - The SDK makes requests that return 401 Unauthorized
   - Is this related to the token format/scope issue?
   - How should customer-specific tokens be generated?

3. **React Error #40**:
   - Is there a known issue with the SDK on localhost?
   - Are there specific DOM requirements or container elements needed?
   - Should I add a specific `<div>` element for the SDK?

4. **Testing Alternatives**:
   - Can I test bank connections directly via Developer Portal?
   - Is there a way to test webhooks without completing the SDK flow?
   - Are there alternative methods for sandbox testing?

## Additional Information

**Network Requests** (from browser DevTools):
```
XHR GET https://link.sandbox.leantech.me/limits/v1/entity [401]
XHR GET https://link.sandbox.leantech.me/link/v1/application [401]

JWT Token decoded (from 401 response):
{
  "customers": [{"id": "381db676-..."}],  // ❌ Wrong customer ID
  "applications": [{"id": "826e0733-..."}] // ✅ Correct app ID
}
```

This suggests the token may not be customer-specific, which might be causing the 401 errors.

## Expected Behavior

Based on the documentation, I expect:
1. `Lean.connect()` opens a popup/iframe for bank selection
2. User selects Lean Mock Bank (sandbox)
3. User authenticates with test credentials
4. SDK sends success callback
5. Backend receives `entity.created` webhook

## Request for Assistance

Could you please advise on:
1. ✅ Correct token format and generation method
2. ✅ How to resolve React Error #40
3. ✅ Whether there are known localhost/sandbox issues
4. ✅ Alternative testing methods if SDK continues to fail

I'm happy to provide additional logs, screenshots, or diagnostic information as needed.

Thank you for your assistance!

---

**Best regards**,  
[Your Name]  
Email: tangjin.hu@mal.ai  
Company: [Your Company]

---

## Attachments (if possible)

1. Screenshot of console errors
2. Network tab showing 401 requests
3. JWT token details (redacted)

