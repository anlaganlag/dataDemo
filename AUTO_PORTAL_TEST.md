# 🚀 自动化Portal测试指南

## ✅ 你现在拥有的

### Customer-Specific Access Token
```
Token: eyJraWQiOi... (已保存在 lean_connect_ready.js)
Customer ID: 1681c34c-a895-41af-9110-e24b278fd659
有效期: 1小时
```

### Token拥有的权限
- ✅ `connect.write` - 可以连接银行
- ✅ `connect.read` - 可以读取连接
- ✅ `customer.read` - 可以读取客户信息
- ✅ `payment.read/write` - 可以处理支付
- ✅ `bank.read` - 可以读取银行信息

---

## 📋 Portal测试 - 完整步骤

### 步骤1: 打开Portal
```
URL: https://dev.leantech.me
```

### 步骤2: 打开开发者工具
```
按键: F12
标签: Console
```

### 步骤3: 粘贴代码
打开文件: `lean_connect_ready.js`
复制全部内容到控制台

或者直接复制这段：
```javascript
Lean.connect({
  app_token: 'eyJraWQiOiJlMjY0N2NiYS0xZGVjLTRlMDAtODhlYS03MTk2NDQ4MGNkNjYiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIiLCJhdWQiOiJodHRwczovL2xpbmsuc2FuZGJveC5sZWFudGVjaC5tZSIsIm5iZiI6MTc1OTgwODAyMCwic2NvcGUiOlsiY3VzdG9tZXIucmVhZCIsImJlbmVmaWNpYXJ5LndyaXRlIiwicGF5bWVudC53cml0ZSIsInBheW1lbnQucmVhZCIsImRlc3RpbmF0aW9uLnJlYWQiLCJjb25uZWN0LndyaXRlIiwiY29ubmVjdC5yZWFkIiwiYXBwbGljYXRpb24ucmVhZCIsImJhbmsucmVhZCIsImtleS5yZWFkIl0sImlzcyI6Imh0dHBzOi8vYXV0aC5zYW5kYm94LmxlYW50ZWNoLm1lIiwiY3VzdG9tZXJzIjpbeyJpZCI6IjE2ODFjMzRjLWE4OTUtNDFhZi05MTEwLWUyNGIyNzhmZDY1OSJ9XSwiZXhwIjoxNzU5ODExNjIwLCJpYXQiOjE3NTk4MDgwMjAsImp0aSI6ImUzZmFiYmY3LTViZGItNDE3My1hNzEwLTYxZDc3YzBlYjQzNSIsImFwcGxpY2F0aW9ucyI6W3siaWQiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIifV19.R9IpOkNIGgteMr7pG5bdg9IjdI0UDrkmXe6GiBfXvaIrnQmoLeNNd2CRnRbffmSPk-5idMXKxtrUzGjKjt1ouEWLZJi01FociYDo0iJHkz7VM4c_AxWsgq_XB1RvfX-FuLQhGhLwVaVF3bxUGOafn5yjtfwMJkH17IeVAIILOwiknhcGwhXw3C1-7H0dAZFrxR-cPPp_ROMMXRv7xcJVlMLBi1MPrQZRQmu1JxdTvEsLcs-RFCUqgb04xQr9UNDF6cHg-SwyRd77QSr4zRCl3bKHf4KaDUn0wztiynsmm6WjpBs6Np_I9mdWYbiA57_yy9vj9-2-7tujd2TCaLIE2w',
  customer_id: '1681c34c-a895-41af-9110-e24b278fd659',
  permissions: ["identity","accounts","transactions","balance"],
  sandbox: true,
  callback: function(r) {
    console.log('✅ 回调:', r);
    if (r.status === 'SUCCESS') {
      alert('Entity ID: ' + r.entity_id);
    }
  }
})
```

### 步骤4: 执行
按回车键

### 步骤5: 选择银行
在Lean弹窗中选择: **Lean Mock Bank**

### 步骤6: 登录
```
Username: sanakemmer9923
Password: zLJxcoBq
```

### 步骤7: 授权
按照界面提示完成授权流程

### 步骤8: 获取Entity ID
- 成功后会弹窗显示Entity ID
- 复制这个ID

### 步骤9: 运行测试
告诉我Entity ID，我会立即运行：
```bash
python test_with_entity.py 1681c34c-a895-41af-9110-e24b278fd659 <Entity_ID>
```

---

## ⚠️ 常见问题

### Q: Token过期怎么办？
A: 运行以下命令重新生成：
```bash
python generate_lean_connect_config.py
```
然后使用新的token

### Q: 看不到Lean弹窗？
A:
1. 检查是否有弹窗拦截
2. 查看控制台是否有错误
3. 确认Portal页面已完全加载

### Q: 登录失败？
A:
1. 确认用户名密码正确
2. 确认选择了 Lean Mock Bank
3. 如果还是失败，截图控制台错误给我

---

## 🎯 成功标志

✅ 控制台显示: `✅ 回调: {status: 'SUCCESS', entity_id: '...'}`
✅ 弹窗显示: `Entity ID: xxx-xxx-xxx`
✅ 无401或其他错误

---

## 📊 测试完成后

获得Entity ID后，我会：

1. ✅ 测试Identity API
2. ✅ 测试Accounts API
3. ✅ 测试Balance API
4. ✅ 测试Transactions API
5. ✅ 验证完整的数据流

最终确认Lean Sandbox集成100%工作！

---

**准备好了吗？去Portal执行吧！** 🚀
