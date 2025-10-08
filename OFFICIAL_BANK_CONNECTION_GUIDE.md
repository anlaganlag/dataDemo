# 🏦 官方Bank Connection指南 (基于Lean文档)

## 📚 文档来源
https://docs.leantech.me/docs/creating-a-bank-connection

## 📋 概述

根据Lean官方文档:

> **连接银行账户使得Lean的API能够进行支付和数据请求。**
> 
> - **Data应用**: Bank connections存储为 **Entities**
> - **Payment应用**: Bank connections存储为 **Payment Sources**

---

## 🔄 完整流程 (官方步骤)

### 步骤1: 创建Customer
✅ **已完成**
- Customer ID: `46340375-ec7b-46c3-a5b3-e7be51804358`
- App User ID: `test0`

### 步骤2: 创建Bank Connection

根据文档,你需要实现以下内容:

#### 方法A: 使用Lean Connect (推荐 - UI方式)

**什么是Lean Connect?**
- Lean提供的预构建UI组件
- 处理整个银行连接流程
- 包括银行选择、登录、MFA等

**实现方式**:

1. **通过Developer Portal** (最简单):
   ```
   1. 访问: https://dev.leantech.me
   2. 导航到: Integration → Test users
   3. 点击: "Add test users" 按钮
   4. 选择Customer和Bank
   5. 使用测试凭证完成连接
   ```

2. **通过API创建Connect会话**:
   ```bash
   POST /connect/v1/sessions
   {
     "customer_id": "46340375-ec7b-46c3-a5b3-e7be51804358",
     "permissions": ["accounts", "transactions", "balance"],
     "bank_identifier": "LEAN_MB1_SAU"
   }
   
   # 返回一个link_url,用户打开后完成连接
   ```

#### 方法B: 创建Entity (Data应用)

对于**Data API**使用场景:

```bash
POST /data/v1/entities
{
  "customer_id": "46340375-ec7b-46c3-a5b3-e7be51804358",
  "bank_identifier": "LEAN_MB1_SAU",
  "type": "ACCOUNT"  # 或其他entity类型
}
```

#### 方法C: 创建Payment Source (Payment应用)

对于**Payment API**使用场景:

```bash
POST /payments/v1/sources
{
  "customer_id": "46340375-ec7b-46c3-a5b3-e7be51804358",
  "bank_identifier": "LEAN_MB1_SAU",
  "destination_id": null  # 用于创建连接
}
```

---

## 🧪 沙盒环境测试

### 使用Lean Mock Bank

**Bank Identifier**: `LEAN_MB1_SAU` (Saudi Arabia Mock Bank)

**测试凭证** (从你的截图):
```
Username: sanakemmer9923
Password: zLJxcoBq

# 其他可用测试用户:
Username: jordanchamplin2609
Password: qyCZWvtVJpo

Username: mandakulas5114
Password: qiVOrCCsjZoN1le
```

**每个测试用户模拟不同的场景**:
- 不同的账户类型 (checking, savings, credit)
- 不同的交易历史
- 不同的验证流程 (Link, Reconnect, MFA等)

---

## 🎯 推荐实施步骤 (你的情况)

基于你当前的设置和需求:

### ✅ 立即可做 - Portal UI方式 (最快)

1. **打开Portal**
   ```
   https://dev.leantech.me
   ```

2. **找到Integration页面**
   - 左侧菜单 → "Integration" 或 "Test users"

3. **添加Test User连接**
   ```
   点击 "Add test users" 按钮
   
   配置:
   - Customer: 46340375-ec7b-46c3-a5b3-e7be51804358
   - Bank: Lean Mock Bank (LEAN_MB1_SAU)
   - Test User: sanakemmer9923
   ```

4. **完成连接流程**
   - 输入测试凭证
   - 授权权限
   - 等待连接成功

5. **验证**
   ```bash
   curl "http://127.0.0.1:8000/api/accounts/46340375-ec7b-46c3-a5b3-e7be51804358"
   
   # 成功会返回账户数据
   ```

---

## 🔑 关键概念理解

### Entity vs Payment Source

| 特性 | Entity | Payment Source |
|------|--------|----------------|
| **用途** | Data API (获取数据) | Payment API (支付) |
| **存储** | Bank connection信息 | 支付来源信息 |
| **API** | `/data/v1/entities` | `/payments/v1/sources` |
| **你的需求** | ✅ 用这个 (财务分析) | ❌ 不需要 |

### Bank Identifier

- `LEAN_MB1_SAU`: Lean Mock Bank - Saudi Arabia
- `LEAN_MB1_UAE`: Lean Mock Bank - UAE  
- `CBD_UAE`: Commercial Bank of Dubai
- 等等...

### Permissions

Data API常用权限:
```json
{
  "permissions": [
    "accounts",      // 账户信息
    "transactions",  // 交易记录  
    "balance",       // 余额
    "identity"       // 用户身份信息
  ]
}
```

---

## 📊 数据流程

```
Customer创建
    ↓
创建Bank Connection (Entity/Payment Source)
    ↓
用户通过Lean Connect授权
    ↓
Lean连接到银行
    ↓
获取并存储银行数据
    ↓
你的API可以访问数据
```

---

## 🐛 故障排除

### 问题: API返回404
**原因**: Bank未连接  
**解决**: 完成上述连接步骤

### 问题: API端点不存在
**原因**: 使用了错误的API版本或端点  
**解决**: 检查API文档,使用正确的端点

### 问题: 权限不足
**原因**: Token scope不包含所需权限  
**解决**: 使用正确的scope获取token

---

## 📚 相关文档

- **创建Customer**: https://docs.leantech.me/docs/creating-a-customer
- **认证**: https://docs.leantech.me/docs/authentication  
- **Bank Connection**: https://docs.leantech.me/docs/creating-a-bank-connection
- **Data API**: https://docs.leantech.me/reference/data-api

---

## 🎯 下一步行动

**现在就去做**:
1. ✅ 访问 https://dev.leantech.me
2. ✅ 在Integration页面添加test user连接
3. ✅ 使用 sanakemmer9923/zLJxcoBq 完成授权
4. ✅ 测试你的API端点
5. ✅ 开始财务数据分析开发

**连接成功的标志**:
```bash
$ curl "http://127.0.0.1:8000/api/accounts/46340375..."

{
  "data": [
    {
      "id": "acc_xxx",
      "name": "Checking Account",
      "type": "CHECKING",
      "balance": 1000.00,
      "currency": "SAR"
    }
  ]
}
```

**而不是404错误!** 🎉
