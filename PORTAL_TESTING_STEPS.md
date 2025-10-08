# 🎯 Portal 测试完整步骤

## ✅ 成功：您已经通过 Portal 连接了银行！

从截图看到：
- Entity ID: `1ca228b5-60ab-4ebb-8f36-12ccb09d052a`
- Bank: LEANMB1_SAU (Lean Mock Bank)
- Customer ID: `343591a0-1525-4ff5-bc0c-75e0f95186aa`

## 🔄 下一步：使用自己的 Customer 测试完整流程

### 步骤 1：通过后端创建新的 Customer

```bash
curl -X POST http://127.0.0.1:8000/api/customers/create
```

输出示例：
```json
{
  "customer_id": "NEW-CUSTOMER-ID",
  "app_user_id": "user_xxxxx",
  "created_at": null
}
```

**记下这个 `customer_id`！**

### 步骤 2：在 Portal 中找到这个 Customer

1. 访问 https://dev.leantech.me
2. 进入 **Customers** 页面
3. 搜索刚才创建的 `customer_id` 或 `app_user_id`

### 步骤 3：在 Portal 中为 Customer 连接银行

1. 点击进入 Customer 详情页
2. 找到 "Connect Bank" 或 "Add Entity" 按钮
3. 选择 **Lean Mock Bank** (LEANMB1_SAU)
4. 使用测试凭证登录：
   - Username: `sanakemmer9923`
   - Password: `zLJxcoBq`
5. 确认连接

### 步骤 4：等待 Webhook

连接成功后，Lean 会发送 webhook 到：
```
https://hookb.in/G90DJjEzW2UE2xPP2BKa
```

访问这个 URL 查看webhook数据。

### 步骤 5：通过后端查询数据

使用刚才创建的 `customer_id`：

```bash
# 替换 YOUR-CUSTOMER-ID 为实际的 ID
CUSTOMER_ID="YOUR-CUSTOMER-ID"

# 1. 获取 Entities
curl http://127.0.0.1:8000/api/customers/$CUSTOMER_ID/entities

# 2. 获取 Accounts
curl http://127.0.0.1:8000/api/accounts/$CUSTOMER_ID

# 3. 获取 Transactions
curl http://127.0.0.1:8000/api/transactions/$CUSTOMER_ID
```

## 🎉 验证成功的标志

- ✅ Portal 显示 Entity 已连接
- ✅ Hookbin 收到 webhook 数据
- ✅ 后端 API 返回账户列表
- ✅ 后端 API 返回交易记录
- ✅ 数据库保存了交易数据

## 🔧 如果遇到问题

### 问题 1：Portal 找不到 Customer

**原因**：Customer 可能需要一些时间同步到 Portal

**解决**：
- 等待几秒钟刷新
- 或直接在 Portal 创建新的测试 Customer

### 问题 2：Webhook 没有收到

**检查**：
1. Webhook URL 是否配置正确
2. Hookbin 是否过期（24小时后会失效）
3. Portal 的 Webhook 设置

**更新 Webhook URL**：
访问 https://hookb.in 创建新的 bin，然后在 `.env` 中更新

### 问题 3：API 返回 401/403

**原因**：Token 权限不足或 Customer 不属于您的应用

**解决**：确保使用自己后端创建的 Customer

## 📊 测试 Checklist

- [ ] 后端创建 Customer 成功
- [ ] Portal 中找到 Customer
- [ ] Portal 中连接银行成功
- [ ] Webhook 接收成功
- [ ] API 查询 Entities 成功
- [ ] API 查询 Accounts 成功
- [ ] API 查询 Transactions 成功
- [ ] 数据库保存成功

## 💡 提示

1. **使用后端创建的 Customer**
   - 确保 Customer 属于您的应用
   - Token 才能正确授权

2. **Sandbox 环境**
   - 所有测试都在 sandbox 模式
   - 数据是模拟的，可以随意测试

3. **Webhook 是关键**
   - 真实应用中，webhook 会触发自动数据同步
   - 确保 webhook URL 可访问

4. **Portal 是强大的调试工具**
   - 可以查看所有 webhook 历史
   - 可以重新发送 webhook
   - 可以模拟各种状态

---

**🎉 恭喜！您已经成功验证了 Lean 集成！**

现在您可以：
1. 继续测试其他功能
2. 实现生产环境的 webhook 处理
3. 等待 SDK 问题解决（或联系 Lean 支持）
