# 🎯 Portal配置重大发现！

## ✅ 关键信息

从Lean Developer Portal ([https://dev.leantech.me/id/826e0733-718b-473a-a563-fa5b7965604b](https://dev.leantech.me/id/826e0733-718b-473a-a563-fa5b7965604b)) 发现：

### Portal提供的官方配置

```javascript
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // ✅ 使用App ID!
  permissions: ["identity","accounts","transactions","balance"],
  customer_id: 'customer_id',
  sandbox: true,
})
```

**关键发现**: 
- ✅ `app_token` 的值是 **App ID** (`826e0733-718b-473a-a563-fa5b7965604b`)
- ✅ **不需要**额外的OAuth Access Token
- ✅ Portal明确指出这就是正确的配置

---

## 🔧 之前的问题

我们一直在纠结：
- ❓ 应该使用OAuth Access Token吗？
- ❓ 需要customer-specific token吗？
- ❓ 需要从Portal获取App Token吗？

**答案**: 都不需要！**直接使用App ID即可**！

---

## ✅ 正确的配置

### 前端代码

```javascript
// ✅ 正确 - 使用App ID作为app_token
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // App ID
  permissions: ["identity", "accounts", "transactions", "balance"],
  customer_id: customerId,  // 动态获取的Customer ID
  sandbox: true,
  callback: handleSuccess,
  exit: handleExit
});
```

### 后端修改

需要更新 `/api/customers/{customer_id}/connect-config` 端点：

```python
@app.get("/api/customers/{customer_id}/connect-config")
async def get_connect_config(customer_id: str):
    settings = get_settings()
    
    return {
        "app_token": settings.lean_app_id,  # ✅ 返回App ID
        "customer_id": customer_id,
        "permissions": ["identity", "accounts", "balance", "transactions"],
        "sandbox": True
    }
```

---

## 🧪 测试步骤

### 1. 打开测试页面

访问：
```
http://127.0.0.1:8000/test-portal-exact.html
```

或（如果使用Live Server）：
```
http://127.0.0.1:5500/public/test-portal-exact.html
```

### 2. 创建Customer

点击"创建Customer"按钮

**预期结果**: 获得Customer ID

### 3. 连接银行

点击"使用Portal配置连接银行"按钮

**预期结果**: 
- ✅ Lean Connect弹窗/页面打开
- ✅ 可以选择银行
- ✅ 可以登录（使用测试凭证）

### 4. 使用测试凭证

在Lean Connect界面：
- 选择: **Lean Mock Bank**
- Username: `sanakemmer9923`
- Password: `zLJxcoBq`

### 5. 完成授权

授权成功后：
- ✅ 前端收到SUCCESS回调
- ✅ 后端收到entity.created webhook
- ✅ 可以查询账户和交易数据

---

## 📊 与之前配置的对比

### ❌ 之前的错误配置

```javascript
Lean.connect({
  app_token: "eyJraWQiOiJlMjY0N2Ni...",  // ❌ 使用OAuth token
  access_token: "eyJ...",                // ❌ 额外的token
  customer_id: customerId,
  // ...
});
```

**问题**: 
- Token中包含特定customer ID
- 与新创建的customer不匹配
- 导致401 Unauthorized错误

### ✅ Portal的正确配置

```javascript
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // ✅ App ID
  // 不需要access_token!
  customer_id: customerId,
  // ...
});
```

**优点**:
- ✅ 简单直接
- ✅ 没有token过期问题
- ✅ 适用于所有customers
- ✅ 符合官方文档

---

## 🎯 后续操作

### 立即测试

1. 打开 `test-portal-exact.html`
2. 按照步骤测试
3. 查看是否还有错误

### 如果成功 ✅

- 更新主要的 `bank-connect.html`
- 移除所有OAuth token相关代码
- 简化配置端点

### 如果仍有问题 ❌

至少我们现在知道：
- ✅ Portal提供的官方配置
- ✅ 可以在支持邮件中引用Portal说明
- ✅ 更有说服力的问题报告

---

## 📧 如果需要联系支持

现在可以更准确地描述问题：

```
I'm following the exact configuration from the Developer Portal:
https://dev.leantech.me/id/826e0733-718b-473a-a563-fa5b7965604b

Portal shows:
  app_token: '826e0733-718b-473a-a563-fa5b7965604b'
  
I'm using exactly this configuration, but still getting errors:
[具体错误信息]
```

---

## 🔍 技术细节

### App Token vs App ID vs OAuth Token

| 名称 | 值 | 用途 |
|------|-----|------|
| App ID | 826e0733-... | 应用标识符 |
| App Token | **同App ID** | LinkSDK配置 ✅ |
| OAuth Access Token | eyJraWQi... | 后端API调用 |

**发现**: 在Lean的术语中，LinkSDK的`app_token`实际上就是App ID！

### 为什么之前会困惑

1. 术语不一致：`app_token`听起来像是一个token，但实际上是App ID
2. OAuth文档与LinkSDK文档分离
3. 示例代码中没有明确说明`app_token`的值来自哪里

---

## ✅ 结论

**Portal是真理来源**！

- ✅ 使用App ID作为`app_token`
- ✅ 不需要OAuth Access Token（在LinkSDK中）
- ✅ 配置简单明了

---

**现在去测试 `test-portal-exact.html` 吧！** 🚀

