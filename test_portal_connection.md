# 🧪 通过Portal手动测试Entity创建

在联系Lean支持之前，先通过Developer Portal手动连接，验证您的集成是否正确。

---

## 🎯 测试目标

验证以下流程是否正常工作：
1. Customer创建 ✅ (已验证)
2. **Entity创建** ← 现在测试这个
3. Webhook接收
4. 数据查询

---

## 📋 操作步骤

### 步骤1: 创建新Customer（通过脚本）

```bash
python test_backend_flow.py
```

**记录输出的Customer ID**，例如:
```
✅ Customer created: 74303c23-c2bb-4d30-a946-19dd8a5761da
```

### 步骤2: 登录Developer Portal

```
URL: https://dev.leantech.me
Email: tangjin.hu@mal.ai
```

### 步骤3: 找到Bank Connection功能

在Portal中查找以下选项之一：
- **Integration** → **Test Users**
- **Bank Connections** → **Add Connection**
- **Customers** → **Connect Bank**
- **Testing** → **Add Test User**

### 步骤4: 连接银行

1. **选择或输入Customer ID**:
   ```
   74303c23-c2bb-4d30-a946-19dd8a5761da
   ```

2. **选择银行**:
   - Bank: **Lean Mock Bank**
   - Identifier: **LEAN_MB1_SAU** (Saudi Arabia)

3. **选择权限**:
   - ✅ Identity
   - ✅ Accounts
   - ✅ Balance
   - ✅ Transactions

4. **使用测试凭证**:
   - Username: `sanakemmer9923`
   - Password: `zLJxcoBq`

5. **完成授权**

### 步骤5: 验证Entity创建

#### 方法A: 在Portal查看

在Portal中应该能看到：
- Customer有关联的Entity
- 显示"Lean Mock Bank"
- 状态为"Active"

#### 方法B: 通过API查询

```bash
# 使用步骤1中的Customer ID
curl "http://127.0.0.1:8000/api/customers/74303c23-c2bb-4d30-a946-19dd8a5761da/entities"
```

**预期成功响应**:
```json
{
  "data": [
    {
      "id": "entity_id_here",
      "customer_id": "74303c23-c2bb-4d30-a946-19dd8a5761da",
      "bank_details": {
        "name": "Lean Mock Bank",
        "identifier": "LEAN_MB1_SAU"
      },
      "permissions": ["identity", "accounts", "balance", "transactions"]
    }
  ]
}
```

### 步骤6: 检查Webhook

查看FastAPI服务器日志，应该显示:

```
📬 Webhook received: entity.created
✅ Entity created successfully!
   Entity ID: xxx-xxx-xxx
   Customer ID: 74303c23-c2bb-4d30-a946-19dd8a5761da
   Bank: Lean Mock Bank
```

### 步骤7: 查询账户数据

```bash
# 查询账户
curl "http://127.0.0.1:8000/api/accounts/74303c23-c2bb-4d30-a946-19dd8a5761da"

# 查询交易
curl "http://127.0.0.1:8000/api/transactions/74303c23-c2bb-4d30-a946-19dd8a5761da"
```

**预期成功响应**: 返回模拟的账户和交易数据

---

## ✅ 测试结果判断

### 场景A: Portal连接成功 ✅

**说明**: 
- 您的后端集成100%正确
- 问题确实在前端SDK
- **可以发送邮件给Lean支持**

**邮件重点**:
```
✅ Backend integration fully working
✅ Entity creation via Portal successful
❌ SDK integration failing with React Error #40
```

### 场景B: Portal连接也失败 ❌

**可能原因**:
- App配置问题
- 权限不足
- Sandbox环境问题

**下一步**:
- 截图Portal错误
- 在邮件中说明Portal也失败
- 请求Lean检查App配置

---

## 📧 根据测试结果调整邮件

### 如果Portal成功

在邮件中添加:

```markdown
## Workaround Verification ✅

I was able to successfully create an Entity via the Developer Portal:

**Steps taken**:
1. Created Customer via API: `74303c23-c2bb-4d30-a946-19dd8a5761da`
2. Connected Lean Mock Bank via Portal UI
3. Entity created successfully
4. Webhook received: `entity.created`
5. Account data query working

**This confirms**:
✅ Backend integration is correct
✅ Permissions are properly configured
✅ Webhooks are functioning
❌ Issue is specific to LinkSDK integration

**Therefore**, the problem is isolated to the frontend SDK initialization,
specifically the React Error #40 when calling Lean.connect().
```

### 如果Portal也失败

在邮件中添加:

```markdown
## Issue Scope

I attempted to create an Entity via both methods:

❌ **Frontend SDK**: React Error #40
❌ **Portal UI**: [describe the error]

This suggests the issue may be with:
- Application configuration
- Sandbox environment permissions
- Customer creation process

Could you please verify my App configuration?
```

---

## 🎯 总结

**在发送邮件前，先通过Portal测试**。这将帮助您：

1. ✅ 确认问题范围（SDK vs 整体集成）
2. ✅ 提供更多诊断信息
3. ✅ 可能发现workaround
4. ✅ 让支持邮件更有针对性

**预计时间**: 5-10分钟

---

**完成Portal测试后，根据结果使用 `LEAN_SUPPORT_EMAIL.md` 模板发送邮件！** 📧

