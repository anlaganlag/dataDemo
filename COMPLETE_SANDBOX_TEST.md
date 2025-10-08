# Lean Sandbox 完整测试指南

## ✅ 准备就绪

### 凭证信息（已验证）
```
App ID: 826e0733-718b-473a-a563-fa5b7965604b
Client Secret: 38323665303733332d373138622d3437
Webhook Secret: I2AnxUbFcgCnzaB9mp137wcGOPfRUdUh
```

### 新创建的Customer（已验证可用）
```
Customer ID: 1681c34c-a895-41af-9110-e24b278fd659
App User ID: sandbox_user_1759806353
状态: ✅ API Token 可成功获取
```

---

## 📋 完整测试流程

### 步骤 1: 在Portal连接银行

#### 1.1 访问Portal
打开浏览器访问: https://dev.leantech.me

#### 1.2 打开开发者控制台
按 **F12** 打开开发者工具，切换到 **Console** 标签

#### 1.3 执行连接代码
在控制台粘贴以下代码并按回车：

```javascript
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',
  customer_id: '1681c34c-a895-41af-9110-e24b278fd659',
  permissions: ['identity', 'accounts', 'transactions', 'balance'],
  sandbox: true,
  callback: function(response) {
    console.log('✅ Lean Connect 回调:', response);
    if (response.status === 'SUCCESS') {
      console.log('🎉 Entity ID:', response.entity_id);
      // 显示弹窗方便复制
      prompt('Entity ID (请复制):', response.entity_id);
    }
  },
  exit: function(response) {
    console.log('❌ 退出:', response);
  }
})
```

#### 1.4 选择银行并登录
1. 在弹出的Lean界面中选择 **Lean Mock Bank**
2. 输入测试凭证：
   - 用户名: `sanakemmer9923`
   - 密码: `zLJxcoBq`
3. 按照提示完成授权流程

#### 1.5 获取Entity ID
- 成功后会弹窗显示 Entity ID
- **复制这个Entity ID** 用于后续测试

---

### 步骤 2: 运行数据测试

连接成功后，使用获得的Entity ID运行测试：

```bash
# 方式1: 使用Python测试脚本
python test_with_entity.py 1681c34c-a895-41af-9110-e24b278fd659 <你的Entity_ID>

# 方式2: 使用完整流程测试（需手动输入Entity ID）
python test_sandbox_full_flow.py
```

---

## 📊 预期测试结果

成功后应该能获取：

### ✅ Identity (身份信息)
```json
{
  "full_name": "...",
  "date_of_birth": "...",
  "national_id": "..."
}
```

### ✅ Accounts (账户列表)
```json
{
  "data": [
    {
      "id": "...",
      "name": "...",
      "type": "SAVINGS",
      "balance": {...}
    }
  ]
}
```

### ✅ Balance (余额)
```json
{
  "amount": "...",
  "currency": "SAR"
}
```

### ✅ Transactions (交易记录)
```json
{
  "data": [
    {
      "description": "...",
      "amount": "...",
      "posted_date": "..."
    }
  ]
}
```

---

## 🔍 问题排查

### 如果看不到Lean弹窗
1. 确认Portal页面已完全加载
2. 检查浏览器控制台是否有JavaScript错误
3. 尝试刷新页面重新执行

### 如果连接失败
1. 确认Customer ID完全正确（无空格）
2. 确认sandbox参数为true
3. 检查Mock Bank登录凭证是否正确

### 如果数据API返回401
1. 确认使用的Entity ID来自刚才连接的结果
2. 确认Customer ID和Entity ID匹配
3. 等待几秒后重试（有时需要同步时间）

---

## 🚀 快速开始

**准备好了吗？** 请执行以下操作：

1. ✅ 打开 https://dev.leantech.me
2. ✅ 打开浏览器控制台 (F12)
3. ✅ 粘贴上面的JavaScript代码
4. ✅ 选择 Lean Mock Bank 并登录
5. ✅ 复制 Entity ID
6. ✅ 告诉我Entity ID，我会立即运行测试

---

## 📝 关于旧Customer的说明

**Customer `42a814c7-5923-44d4-9877-2b79a3352dc6`** 虽然在Portal可见，但API访问已失效。可能原因：

- Sandbox Customer有过期时间
- 数据已被归档或清理
- 需要重新连接激活

**建议使用新Customer进行所有测试。**
