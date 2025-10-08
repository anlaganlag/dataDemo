# 🔧 401 Unauthorized - Token问题修复

## 🔍 问题诊断

### 错误信息
```
GET https://link.sandbox.leantech.me/limits/v1/entity [HTTP/2 401]
GET https://link.sandbox.leantech.me/link/v1/application [HTTP/2 401]
```

### 根本原因

当前使用的OAuth Access Token包含特定的customer ID：
```json
{
  "customers": [{"id": "381db676-73a6-47c8-8bac-dbdaa76cd612"}]
}
```

但新创建的Customer ID是：`994a6ba9-e218-4b2b-801e-ec98f0f6966c`

**Token中的customer与实际customer不匹配 → 401 Unauthorized**

---

## ✅ 解决方案

### 方案1：使用App Token（推荐）⭐

根据[Lean官方文档](https://docs.leantech.me/docs/creating-a-bank-connection)，应该使用**App Token**而不是OAuth Access Token。

#### 步骤：

1. **登录Lean Developer Portal**
   ```
   https://dev.leantech.me
   Email: tangjin.hu@mal.ai
   ```

2. **获取App Token**
   - 导航到: **Settings** → **API Keys** 或 **App Tokens**
   - 复制 **App Token**（不是Client ID/Secret）
   - 格式类似: `app_sandbox_xxxxxxxxxxxx`

3. **更新.env文件**
   ```env
   # 添加新的配置
   LEAN_APP_TOKEN=app_sandbox_xxxxxxxxxxxx
   ```

4. **修改后端代码** (`app/main.py`)
   ```python
   @app.get("/api/customers/{customer_id}/connect-config")
   async def get_connect_config(customer_id: str):
       # 直接使用App Token
       app_token = os.getenv("LEAN_APP_TOKEN")
       
       return {
           "app_token": app_token,  # ✅ 使用App Token
           "customer_id": customer_id,
           "permissions": ["identity", "accounts", "balance", "transactions"],
           "sandbox": True
       }
   ```

---

### 方案2：Customer-Specific Token

如果方案1不可行，需要为每个customer生成专用token：

#### API调用（待验证）：
```python
POST https://sandbox.leantech.me/customers/{customer_id}/token
Authorization: Bearer {oauth_access_token}
Content-Type: application/json

{
  "permissions": ["identity", "accounts", "balance", "transactions"]
}
```

**注意**：此端点可能需要特定权限或不存在于沙盒环境。

---

### 方案3：Portal手动连接（临时方案）

直接在Developer Portal中连接银行：

1. 访问 https://dev.leantech.me
2. 导航到: **Integration** → **Test Users**
3. 点击 **Add Test Users**
4. 选择或输入Customer ID: `994a6ba9-e218-4b2b-801e-ec98f0f6966c`
5. 选择银行: **Lean Mock Bank**
6. 使用测试凭证:
   - Username: `sanakemmer9923`
   - Password: `zLJxcoBq`
7. 完成授权

---

## 🚀 快速修复（方案1实施）

### 1. 获取App Token

登录Portal并获取App Token

### 2. 更新配置

在 `.env` 文件中添加:
```env
LEAN_APP_TOKEN=your_app_token_here
```

### 3. 更新 `app/config.py`

```python
class Settings(BaseSettings):
    # Lean API Credentials
    lean_app_id: str
    lean_client_secret: str
    lean_app_token: str  # ✅ 添加这一行
    
    # ... 其他配置
```

### 4. 更新 `app/main.py`

```python
@app.get("/api/customers/{customer_id}/connect-config")
async def get_connect_config(customer_id: str):
    settings = get_settings()
    
    return {
        "app_token": settings.lean_app_token,  # ✅ 使用App Token
        "customer_id": customer_id,
        "permissions": ["identity", "accounts", "balance", "transactions"],
        "sandbox": True
    }
```

### 5. 重启服务器

```bash
# 停止当前服务器
# 重新启动
uvicorn app.main:app --reload
```

### 6. 测试

刷新浏览器并重新测试连接银行功能。

---

## 🔍 验证修复

### 成功的标志：

1. **不再有401错误**
   ```
   ✅ GET https://link.sandbox.leantech.me/link/v1/application [200 OK]
   ```

2. **Lean Connect弹窗正常打开**
   - 显示银行列表
   - 可以选择Lean Mock Bank
   - 可以输入测试凭证

3. **连接成功**
   - 前端收到SUCCESS回调
   - 后端收到entity.created webhook

---

## 📚 相关文档

### Lean官方文档
- [Creating a Bank Connection](https://docs.leantech.me/docs/creating-a-bank-connection)
- [LinkSDK Web](https://docs.leantech.me/docs/web)
- [Authentication](https://docs.leantech.me/docs/authentication)

### 关键引用

从官方文档：
```javascript
Lean.connect({
    app_token: "YOUR_APP_TOKEN",  // ✅ 使用App Token
    customer_id: "customer_id",
    permissions: ["identity", "accounts", "balance", "transactions"],
    sandbox: true
})
```

**app_token** 应该是：
- ✅ 从Lean Dashboard获取的App Token
- ❌ 不是通过OAuth获取的Access Token

---

## ⚠️ 重要说明

### OAuth Access Token vs App Token

| | OAuth Access Token | App Token |
|---|---|---|
| 用途 | 服务端API调用 | LinkSDK前端集成 |
| Scope | 可能限定特定customer | 适用于所有customers |
| 获取方式 | OAuth2 client_credentials | Dashboard复制 |
| 格式 | JWT (eyJ...) | app_sandbox_xxx |
| 有效期 | 通常1小时 | 长期有效 |

**当前问题**：使用了OAuth Access Token，但它只对特定customer有效。

**解决方案**：使用App Token，它对所有customers都有效。

---

## 🎯 下一步操作

1. ✅ 登录Lean Developer Portal
2. ✅ 获取App Token
3. ✅ 更新.env和代码
4. ✅ 重启服务器
5. ✅ 测试连接银行

---

**完成时间**: 2025-10-06  
**状态**: 等待App Token  
**优先级**: 🔴 高 - 必须修复才能连接银行

---

**如果无法从Portal获取App Token，请告诉我，我们可以尝试方案2或方案3！**

