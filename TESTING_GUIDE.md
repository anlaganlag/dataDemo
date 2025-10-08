# 🧪 Lean API 集成测试指南

## ✅ 当前状态

- ✅ API服务运行中: http://127.0.0.1:8000
- ✅ OAuth认证正常
- ✅ Customer已创建: `46340375-ec7b-46c3-a5b3-e7be51804358`
- ⏳ 需要连接测试银行

## 🏦 使用Lean Mock Bank测试 (推荐)

### 步骤1: 在Developer Portal连接银行

1. **访问Portal**: https://dev.leantech.me
2. **导航到**: `Bank connections` 或 `Integration` 部分
3. **点击**: "Add connection" 或 "Add test users"
4. **选择Customer**: `46340375-ec7b-46c3-a5b3-e7be51804358` (app_user_id: `test0`)
5. **选择银行**: `Lean Mock Bank` (LEAN_MB1_SAU)

### 步骤2: 使用测试凭证登录

从Portal提供的测试用户中选择一个:

#### 推荐测试用户:
```
Username: sanakemmer9923
Password: zLJxcoBq
```

#### 其他可用测试用户:
```
Username: jordanchamplin2609
Password: qyCZWvtVJpo

Username: mandakulas5114  
Password: qiVOrCCsjZoN1le

Username: azaleetreutel9392
Password: ad4OLowHWqAbLZF

Username: paulemard8905
Password: XIzJApDwK
```

### 步骤3: 完成银行连接流程

1. 输入测试用户凭证
2. 同意权限请求 (accounts, transactions, balance)
3. 完成验证流程
4. 等待连接成功确认

### 步骤4: 测试API

连接成功后,测试以下端点:

```bash
# 1. 获取账户列表
curl "http://127.0.0.1:8000/api/accounts/46340375-ec7b-46c3-a5b3-e7be51804358"

# 2. 获取交易记录
curl "http://127.0.0.1:8000/api/transactions/46340375-ec7b-46c3-a5b3-e7be51804358"

# 3. 获取账户余额 (需要account_id)
curl "http://127.0.0.1:8000/api/balance/46340375-ec7b-46c3-a5b3-e7be51804358/{account_id}"

# 4. 查询保存的交易
curl "http://127.0.0.1:8000/api/db/transactions?customer_id=46340375-ec7b-46c3-a5b3-e7be51804358"
```

## 🎯 测试检查清单

- [ ] 在Portal连接Lean Mock Bank
- [ ] 使用测试凭证登录
- [ ] 验证accounts端点返回数据
- [ ] 验证transactions端点返回数据
- [ ] 检查数据自动保存到SQLite
- [ ] 测试webhook接收 (如果配置)

## 🔍 验证成功的标志

**成功的accounts响应示例:**
```json
{
  "data": [
    {
      "id": "account-id-here",
      "name": "Checking Account",
      "type": "CHECKING",
      "balance": 1000.00,
      "currency": "SAR"
    }
  ]
}
```

**成功的transactions响应示例:**
```json
[
  {
    "id": 1,
    "transaction_id": "tx-id-here",
    "customer_id": "46340375-ec7b-46c3-a5b3-e7be51804358",
    "amount": -50.00,
    "currency": "SAR",
    "description": "Purchase",
    "transaction_date": "2024-01-15T10:30:00"
  }
]
```

## 📚 参考资源

- **Developer Portal**: https://dev.leantech.me
- **API Documentation**: 查看邮件中的链接
- **Lean Data Guide**: 密码 `j7sg6hk9`
- **本地API文档**: http://127.0.0.1:8000/docs

## 🐛 故障排除

### 问题: 404 Not Found
- **原因**: 银行账户未连接
- **解决**: 完成上述银行连接步骤

### 问题: 401 Unauthorized  
- **原因**: Token过期或无效
- **解决**: Token自动刷新,检查凭证配置

### 问题: 数据未保存到数据库
- **原因**: save_to_db参数为false
- **解决**: 使用 `?save_to_db=true` 或默认即可

## 🎉 完成后

成功测试后,你可以:
1. ✅ 验证完整的数据流程
2. ✅ 检查财务分析功能
3. ✅ 准备生产环境部署
4. ✅ 回复Lean团队确认集成成功
