# Lean Sandbox 完整测试指南

## Customer ID
```
42a814c7-5923-44d4-9877-2b79a3352dc6
```

## ✅ 已验证功能

### 1. OAuth Token 生成
- ✅ API Token (scope: api)
- ✅ Customer-scoped Token (scope: customer.42a814c7-5923-44d4-9877-2b79a3352dc6)

### 2. Customer 创建
- ✅ 通过 `POST /customers/v1` 成功创建
- ✅ 代理问题已修复 (添加 `trust_env=False`)

## 🔧 Portal 手动连接步骤

### 步骤 1: 访问 Portal
访问: https://dev.leantech.me

### 步骤 2: 配置 Lean Connect
使用以下配置：

```javascript
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // App ID
  customer_id: '42a814c7-5923-44d4-9877-2b79a3352dc6',
  permissions: ['identity', 'accounts', 'transactions', 'balance'],
  sandbox: true
})
```

### 步骤 3: 选择银行
选择: **Lean Mock Bank**

### 步骤 4: 登录凭证
- **用户名**: `sanakemmer9923`
- **密码**: `zLJxcoBq`

### 步骤 5: 完成连接
按照Portal界面提示完成连接流程

## 📊 连接后数据查询

连接成功后，使用以下脚本查询数据：

```bash
# 查询 Entities
python test_existing_customer.py
```

或使用后端API：

```bash
# 获取所有 Entities
curl "http://127.0.0.1:8000/api/customers/42a814c7-5923-44d4-9877-2b79a3352dc6/entities"

# 获取账户
curl "http://127.0.0.1:8000/api/accounts/42a814c7-5923-44d4-9877-2b79a3352dc6"

# 获取交易
curl "http://127.0.0.1:8000/api/transactions/42a814c7-5923-44d4-9877-2b79a3352dc6"
```

## 🔍 问题排查

### 401 错误
如果遇到401错误，说明：
1. Customer还没有在Portal连接银行
2. 需要先在Portal完成连接流程

### 403 错误
如果遇到403错误，说明：
1. Token权限不足
2. 需要使用正确的scope (api 或 customer.{customer_id})

## 🎯 完整测试流程

1. ✅ **已完成**: 修复代理问题
2. ✅ **已完成**: 修复API endpoint路径
3. ✅ **已完成**: Customer创建成功
4. ✅ **已完成**: Token生成成功
5. ⏳ **待完成**: 在Portal连接Mock Bank
6. ⏳ **待完成**: 查询账户和交易数据

## 📝 关键修复

### 修复1: 代理超时问题
```python
# 所有 httpx.AsyncClient 添加 trust_env=False
client = httpx.AsyncClient(timeout=30.0, trust_env=False)
```

### 修复2: API Endpoint
```python
# 正确的endpoint
POST /customers/v1  # ✅ 正确
POST /customers/v1/users  # ❌ 错误
```

### 修复3: 响应状态码
```python
# API返回200而不是201
if response.status_code in [200, 201]:  # 接受两种状态码
```

## 🚀 下一步

1. 在Portal手动连接银行
2. 确认Entity创建成功
3. 使用后端API查询数据
4. 验证Webhook接收事件

## 📞 支持

如有问题，联系Lean支持：
- Email: support@leantech.me
- 文档: https://docs.leantech.me
