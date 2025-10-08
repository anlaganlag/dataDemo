# 🎓 理解Lean的Customer和Bank连接

## 📊 概念解释

### 1. Customer (客户)
**Customer** = 你的应用中的用户

```
你的应用用户 "test0" 
    ↓
Lean Customer ID: 46340375-ec7b-46c3-a5b3-e7be51804358
```

**已完成**: ✅ Customer已创建

---

### 2. Bank Connection (银行连接)
**Bank Connection** = Customer连接到真实银行账户

```
Customer (46340375...)
    ↓ (需要连接)
    ↓
Bank Account (银行账户)
    ↓
Accounts (活期/储蓄/信用卡)
Transactions (交易记录)
Balance (余额)
```

**当前状态**: ❌ 还没有连接银行

---

## 🔍 为什么报404错误?

### 错误信息:
```
404 Not Found for url:
https://sandbox.leantech.me/data/v1/customers/46340375.../accounts
```

### 原因:
```
Customer存在 ✅
    ↓
Bank未连接 ❌ ← 这里是问题!
    ↓
没有accounts数据 ← 所以返回404
```

---

## 🎯 完整流程图

```
步骤1: 创建Customer
━━━━━━━━━━━━━━━━━━━━━━━━
你的应用                 Lean API
   │                        │
   ├─ 创建用户 "test0"  ───→ │
   │                        │
   │ ←─── Customer ID ──────┤
   │    46340375-ec7b...    │
   
✅ 已完成


步骤2: 连接银行 (Lean Connect)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Lean Portal/API          Lean Mock Bank
   │                        │
   ├─ 创建连接会话 ─────────→ │
   │                        │
   ├─ 用户登录银行 ─────────→ │
   │   (sanakemmer9923)     │
   │   (zLJxcoBq)          │
   │                        │
   │ ←──── 授权成功 ────────┤
   │                        │
   │  获取账户信息           │
   
❌ 待完成 ← 你在这一步!


步骤3: 获取数据
━━━━━━━━━━━━━━━━━━━━━━━━
你的API                 Lean API
   │                        │
   ├─ GET /accounts ───────→ │
   │                        │
   │ ←──── 返回账户 ────────┤
   │                        │
   ├─ GET /transactions ───→ │
   │                        │
   │ ←──── 返回交易 ────────┤
   
⏳ 等待步骤2完成后才能进行
```

---

## 🛠️ 如何连接银行?

### 方式1: 通过Developer Portal (最简单)

1. **打开**: https://dev.leantech.me
2. **登录**: tangjin.hu@mal.ai
3. **找到**: "Bank connections" 或 "Integration" → "Test users"
4. **操作**:
   ```
   a. 点击 "Add test users" 或 "Connect bank"
   b. 选择你的 Customer: 46340375-ec7b-46c3-a5b3-e7be51804358
   c. 选择银行: Lean Mock Bank (LEAN_MB1_SAU)
   d. 输入测试凭证:
      Username: sanakemmer9923
      Password: zLJxcoBq
   e. 完成授权流程
   ```

### 方式2: 通过API创建连接会话

```python
# 创建Lean Connect会话
POST https://sandbox.leantech.me/connect/v1/sessions
{
  "customer_id": "46340375-ec7b-46c3-a5b3-e7be51804358",
  "permissions": ["accounts", "transactions", "balance"]
}

# 返回一个URL,打开后用测试凭证登录
```

---

## 📝 类比理解

想象你在开发一个记账应用:

### 传统方式:
```
用户手动输入每笔交易 → 保存到你的数据库
```

### Lean方式:
```
1. 用户在你的应用注册 
   → 创建Lean Customer ✅

2. 用户授权连接银行 
   → Lean Connect流程 ❌ (待完成)

3. Lean自动获取银行数据 
   → 你的API获取数据 ⏳

4. 你进行财务分析 
   → 展示给用户 ⏳
```

---

## 🔑 关键点

1. **Customer** = 身份标识
   - 已创建 ✅
   - 只是一个ID,本身没有数据

2. **Bank Connection** = 数据来源
   - 未连接 ❌
   - 没有这个就没有accounts/transactions数据

3. **测试环境** = 使用Mock Bank
   - Lean提供测试银行
   - 使用测试凭证 (sanakemmer9923/zLJxcoBq)
   - 不会连接真实银行

---

## ✅ 下一步行动

### 立即操作:
1. 访问 https://dev.leantech.me
2. 找到 Integration 或 Bank connections 页面
3. 使用测试凭证连接Mock Bank
4. 连接成功后,再次测试API

### 验证成功:
```bash
# 这个命令会返回账户数据,而不是404
curl "http://127.0.0.1:8000/api/accounts/46340375-ec7b-46c3-a5b3-e7be51804358"
```

---

## 🆘 还是不清楚?

可以这样理解:
- **Customer** = 一个空钱包 (已创建)
- **Bank Connection** = 往钱包里放钱 (需要完成)
- **API查询** = 看钱包里有多少钱 (钱包空的当然看不到数据)

**你需要先"连接银行"(放钱进去),才能"查询数据"(看到钱)!**
