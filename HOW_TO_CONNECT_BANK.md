# 🏦 如何连接Customer到银行 - 完整指南

## 📊 当前状况

### ✅ 已完成:
- Customer创建成功
  - Customer ID: `46340375-ec7b-46c3-a5b3-e7be51804358`
  - App User ID: `test0`

### ❌ 未完成:
- Bank Connection (银行连接)
- 这就是为什么API返回404的原因!

---

## 🔍 理解概念

### 什么是Customer?
```
Customer = 你应用中的用户身份
         = 一个空的数据容器
         = 还没有任何银行数据
```

### 什么是Bank Connection?
```
Bank Connection = 连接到真实银行账户
                = 授权Lean获取银行数据
                = 填充Customer的数据容器
```

### 为什么返回404?
```
你的请求: GET /accounts/{customer_id}
          ↓
Lean检查: Customer有银行连接吗?
          ↓
回答: 没有! → 返回404 Not Found
```

---

## ✅ 解决方案 - 通过Developer Portal连接

### 步骤1: 访问Portal
```
URL: https://dev.leantech.me
登录: tangjin.hu@mal.ai
```

### 步骤2: 找到Integration页面
在左侧菜单查找:
- "Integration" 或
- "Bank connections" 或  
- "Test users" 或
- "Getting started"

### 步骤3: 添加Test User连接
你应该能看到类似的界面(参考你的截图):

```
┌─────────────────────────────────────────┐
│  Test users                             │
│                                         │
│  [ Add test users ] 按钮                │
│                                         │
│  Username         Password    Link      │
│  sanakemmer9923   zLJxcoBq    🔗       │
│  jordanchamplin.. qyCZWvtVJpo 🔗       │
│  ...                                    │
└─────────────────────────────────────────┘
```

**操作**:
1. 点击 **"Add test users"** 按钮
2. 或者点击某个test user旁边的链接图标 🔗

### 步骤4: 关联到你的Customer

可能会要求你:
1. **选择或输入Customer ID**: 
   ```
   46340375-ec7b-46c3-a5b3-e7be51804358
   ```

2. **选择银行**:
   ```
   Lean Mock Bank (LEAN_MB1_SAU)
   ```

3. **选择权限**:
   ```
   ✓ Accounts
   ✓ Transactions
   ✓ Balance
   ✓ Identity
   ```

### 步骤5: 使用测试凭证登录

当打开银行连接页面时,使用:
```
Username: sanakemmer9923
Password: zLJxcoBq
```

### 步骤6: 完成授权

1. 登录后会显示Mock Bank界面
2. 确认授权请求
3. 等待连接成功消息
4. 返回Portal查看连接状态

---

## 🧪 验证连接成功

### 方式1: 通过Portal查看
在Portal中应该能看到:
- Customer有关联的bank connection
- 显示账户数量
- 连接状态为"Active"

### 方式2: 通过API测试
```bash
# 这个命令现在应该返回账户数据,而不是404
curl "http://127.0.0.1:8000/api/accounts/46340375-ec7b-46c3-a5b3-e7be51804358"

# 预期成功响应:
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

# 获取交易
curl "http://127.0.0.1:8000/api/transactions/46340375-ec7b-46c3-a5b3-e7be51804358"
```

---

## 🎯 关键点总结

1. **Customer** ≠ **Bank Connection**
   - Customer只是身份标识
   - Bank Connection才有实际数据

2. **必须先连接银行,才能获取数据**
   - 没连接 → 404 Not Found
   - 已连接 → 返回数据

3. **沙盒环境使用Mock Bank**
   - 不是真实银行
   - 使用测试凭证
   - 数据是模拟的

4. **Portal是最简单的方式**
   - UI操作清晰
   - 不需要复杂的API调用
   - 适合测试和开发

---

## 🔄 完整流程图

```
1. 创建Customer (已完成 ✅)
   ↓
2. 连接Bank (待完成 ❌)
   ├─ Portal: Add test users
   ├─ 选择Customer
   ├─ 选择Mock Bank  
   ├─ 使用测试凭证登录
   └─ 授权成功
   ↓
3. 获取数据 (等待步骤2完成)
   ├─ GET /accounts → 返回账户
   ├─ GET /transactions → 返回交易
   └─ 保存到数据库
   ↓
4. 财务分析 (最终目标)
   └─ 基于交易数据进行分析
```

---

## ❓ 常见问题

**Q: 为什么API创建连接总是失败?**
A: 可能需要特定的权限或端点。Portal UI是推荐的方式。

**Q: test user是什么?**
A: Lean提供的模拟银行账户,用于测试。每个都有不同的数据场景。

**Q: 连接后数据会实时更新吗?**
A: Mock Bank的数据是静态的。真实环境会定期同步。

**Q: 可以连接多个银行吗?**
A: 可以!一个Customer可以连接多个银行账户。

---

## 📞 需要帮助?

1. 查看Lean Data Guide (邮件密码: j7sg6hk9)
2. 联系Lean支持团队 (邮件中的联系人)
3. 查看API文档: https://docs.leantech.me

---

**现在去Portal完成银行连接,然后回来测试API吧!** 🚀
