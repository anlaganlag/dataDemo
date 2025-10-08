# 下一步：在Portal连接银行

## ✅ 已完成的准备工作

1. ✅ **修复代理问题** - 所有API调用添加 `trust_env=False`
2. ✅ **修复API路径** - 使用正确的 `/customers/v1` endpoint
3. ✅ **创建Customer成功** - 新Customer已准备就绪

## 📋 新创建的Customer信息

```
Customer ID: 1681c34c-a895-41af-9110-e24b278fd659
App User ID: sandbox_user_1759806353
App ID: 826e0733-718b-473a-a563-fa5b7965604b
```

## 🔗 Portal连接步骤

### 步骤 1: 打开Portal
访问: https://dev.leantech.me

### 步骤 2: 打开浏览器控制台
按 F12 打开开发者工具，进入 Console 标签

### 步骤 3: 执行连接代码
在控制台粘贴并执行以下代码：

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
      alert('Entity ID: ' + response.entity_id);
    }
  },
  exit: function(response) {
    console.log('❌ Lean Connect 退出:', response);
  }
})
```

### 步骤 4: 选择银行
在弹出的Lean界面中：
- 选择 **Lean Mock Bank**

### 步骤 5: 登录Mock Bank
使用以下测试凭证：
- **用户名**: `sanakemmer9923`
- **密码**: `zLJxcoBq`

### 步骤 6: 完成连接
- 按照界面提示完成授权
- 成功后会在控制台显示 Entity ID
- 复制这个 Entity ID

### 步骤 7: 测试数据
获得Entity ID后，运行测试脚本：

```bash
# 使用新的Entity ID运行测试
python test_with_entity.py 1681c34c-a895-41af-9110-e24b278fd659 <你的Entity ID>
```

## 🔍 问题排查

### 如果看不到Lean弹窗
1. 检查浏览器控制台是否有错误
2. 确认已加载 Lean SDK
3. 尝试刷新页面重试

### 如果连接失败
1. 确认Customer ID正确
2. 确认App Token正确
3. 检查sandbox参数是否为true

## 📊 预期测试结果

连接成功后，测试脚本应该能够获取：

1. ✅ **Identity** - 用户身份信息
2. ✅ **Accounts** - 银行账户列表
3. ✅ **Balance** - 账户余额
4. ✅ **Transactions** - 交易记录
5. ✅ **Entities** - 已连接的银行实体

## 💡 提示

- Mock Bank数据是预设的测试数据
- 可以多次连接测试不同场景
- Entity ID在成功连接后会在callback中返回
- 如果需要重新测试，可以创建新的Customer

## 🚀 准备好了吗？

当你在Portal完成银行连接并获得Entity ID后，告诉我Entity ID，我会立即运行完整测试！
