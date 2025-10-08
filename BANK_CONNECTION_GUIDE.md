# 🏦 Lean银行连接完整指南

基于官方文档实现: https://docs.leantech.me/docs/creating-a-bank-connection

---

## 📋 概述

根据Lean官方文档，连接银行账户需要以下步骤：

1. ✅ **创建Customer** - 标识您的用户
2. ✅ **实现LinkSDK** - 使用`Lean.connect()`方法
3. ✅ **处理Webhook** - 接收`entity.created`事件

---

## 🎯 核心概念

### Entity 模型

**Entity** 映射到用户与特定银行的整个关系。

```json
{
  "id": "f6dcc0ae-20c6-318c-bdba-49fb2ced41ce",
  "customer_id": "6bc2336a-6d74-4e59-a492-65313423a8f8",
  "bank_identifier": "ENBD_UAE",
  "permissions": {
    "identity": true,
    "accounts": true,
    "balance": true,
    "transactions": true,
    "identities": false,
    "standing_orders": false,
    "scheduled_payments": false,
    "direct_debits": false,
    "beneficiaries": false
  }
}
```

### UAE权限说明

在UAE地区，只有以下权限相关：
- ✅ `identity` (仅适用于零售账户)
- ✅ `accounts`
- ✅ `balance`
- ✅ `transactions`

其余权限始终为`false`。

---

## 🚀 实现步骤

### 步骤1: 创建Customer

**后端API** (`app/main.py`):

```python
@app.post("/api/customers/create")
async def create_customer(
    app_user_id: Optional[str] = None,
    connector: LeanBankConnector = Depends(get_lean_connector)
):
    """创建Lean Customer"""
    result = await connector.create_customer(app_user_id)
    return result
```

**测试**:
```bash
curl -X POST http://127.0.0.1:8000/api/customers/create
```

**响应**:
```json
{
  "customer_id": "6bc2336a-6d74-4e59-a492-65313423a8f8",
  "app_user_id": "user_abc123",
  "created_at": "2025-10-06T12:00:00Z"
}
```

---

### 步骤2: 实现Lean Connect

**前端实现** (基于官方文档):

```html
<script src="https://cdn.leantech.me/link/sdk/web/v2/stable/lean-sdk.js"></script>

<script>
function connectAccount(customer_id) {
    Lean.connect({
        app_token: "YOUR_APP_TOKEN",
        customer_id: customer_id,
        permissions: ["identity", "accounts", "balance", "transactions"],
        sandbox: true,
        
        callback: (response) => {
            if (response.status === "SUCCESS") {
                console.log("✅ 连接成功:", response.message);
                // Entity详情将通过webhook发送到后端
            } else if (response.status === "ERROR") {
                console.error("❌ 连接失败:", response.message);
            }
        },
        
        exit: (response) => {
            if (response.status === "CANCELLED") {
                console.log("⚠️ 用户取消");
            }
        }
    });
}
</script>
```

**回调响应格式**:
```json
{
    "status": "SUCCESS",
    "method": "LINK",
    "message": "Customer created entity successfully"
}
```

**重要**: 
- ❌ 不使用 `Lean.Link()`（旧方法）
- ✅ 使用 `Lean.connect()`（官方推荐）
- 🔒 Entity详情不会直接返回给前端
- 📬 详情通过webhook发送到后端

---

### 步骤3: 处理entity.created Webhook

**Webhook格式** (官方文档):

```json
{
    "type": "entity.created",
    "message": "An entity object has been created.",
    "payload": {
        "id": "f08fb010-878f-407a-9ac2-a7840fb56185",
        "customer_id": "6bc2336a-6d74-4e59-a492-65313423a8f",
        "permissions": ["transactions", "balance", "identity", "accounts"],
        "bank_details": {
          "name": "Lean Mock Bank",
          "identifier": "LEANMB2",
          "logo": "https://cdn.leantech.me/img/banks/white-lean.png",
          "main_color": "#1beb75",
          "background_color": "#001E26"
        }
    },
    "timestamp": "2020-10-10T17:19:00.059933Z"
}
```

**后端处理** (`app/main.py`):

```python
@app.post("/api/webhooks/lean")
async def receive_webhook(payload: dict, ...):
    event_type = payload.get("type")
    
    if event_type == "entity.created":
        entity_id = payload["payload"]["id"]
        customer_id = payload["payload"]["customer_id"]
        bank_name = payload["payload"]["bank_details"]["name"]
        
        print(f"✅ Entity created: {entity_id}")
        print(f"   Customer: {customer_id}")
        print(f"   Bank: {bank_name}")
        
        # 保存entity_id到数据库供后续使用
```

---

## 📁 项目文件结构

```
lean/
├── app/
│   ├── main.py              # FastAPI主应用 ✅
│   ├── lean_client.py       # OAuth客户端 ✅
│   ├── lean_connect.py      # 银行连接模块 ✅ 新增
│   ├── config.py            # 配置管理 ✅
│   └── models.py            # 数据模型 ✅
│
├── public/
│   ├── index.html           # 原有实现
│   └── bank-connect.html    # 官方文档实现 ✅ 新增
│
└── BANK_CONNECTION_GUIDE.md # 本文档 ✅ 新增
```

---

## 🛠️ API端点清单

### 新增的端点

| 方法 | 端点 | 功能 |
|------|------|------|
| POST | `/api/customers/create` | 创建Customer |
| GET | `/api/customers/{customer_id}/connect-config` | 获取连接配置（含app_token） |
| GET | `/api/customers/{customer_id}/entities` | 获取Customer的所有Entity |
| GET | `/api/entities/{entity_id}` | 获取Entity详情 |
| DELETE | `/api/entities/{entity_id}` | 删除Entity（断开银行）|
| POST | `/api/webhooks/lean` | 接收webhook（已改进）|

---

## 🧪 完整测试流程

### 1. 启动FastAPI服务

```bash
# 确保已创建.env文件
uvicorn app.main:app --reload
```

访问: http://127.0.0.1:8000/docs

### 2. 打开前端页面

在浏览器中打开:
```
http://127.0.0.1:8000/bank-connect.html
```

或使用Node.js服务器:
```bash
npm start
# 访问: http://localhost:3000/bank-connect.html
```

### 3. 测试步骤

#### 步骤1: 创建Customer
点击"创建Customer"按钮

**预期结果**:
```
✅ Customer创建成功！
Customer ID: 6bc2336a-6d74-4e59-a492-65313423a8f8
```

#### 步骤2: 连接银行
点击"连接银行"按钮

**会打开Lean Connect弹窗**:
1. 选择: **Lean Mock Bank**
2. 输入测试凭证:
   - Username: `sanakemmer9923`
   - Password: `zLJxcoBq`
3. 授权权限
4. 完成连接

**预期结果**:
```
✅ Customer created entity successfully
方法: LINK
```

#### 步骤3: 查看Entity
点击"查看Entity"按钮

**预期结果**:
```
✅ 已连接的银行:
╔═══════════════════════╗
║ Lean Mock Bank        ║
║ Entity ID: f08fb...   ║
║ identity | accounts   ║
║ balance | transactions║
╚═══════════════════════╝
```

#### 步骤4: 查看Webhook日志

在FastAPI服务器终端查看:
```
📬 Webhook received: entity.created
✅ Entity created successfully!
   Entity ID: f08fb010-878f-407a-9ac2-a7840fb56185
   Customer ID: 6bc2336a-6d74-4e59-a492-65313423a8f
   Bank: Lean Mock Bank
   Permissions: identity, accounts, balance, transactions
```

---

## 🔧 测试API端点（命令行）

### 创建Customer
```bash
curl -X POST http://127.0.0.1:8000/api/customers/create
```

### 获取连接配置
```bash
curl http://127.0.0.1:8000/api/customers/{CUSTOMER_ID}/connect-config
```

### 查看Entity列表
```bash
curl http://127.0.0.1:8000/api/customers/{CUSTOMER_ID}/entities
```

### 查看账户信息
```bash
curl http://127.0.0.1:8000/api/accounts/{CUSTOMER_ID}
```

### 查看交易记录
```bash
curl http://127.0.0.1:8000/api/transactions/{CUSTOMER_ID}
```

---

## 🐛 故障排除

### 问题1: 404 Not Found (获取账户时)

**原因**: Customer还没有连接银行

**解决**:
1. 确保已经通过Lean Connect完成银行连接
2. 检查是否收到`entity.created` webhook
3. 使用`/api/customers/{customer_id}/entities`确认Entity已创建

### 问题2: Webhook没有收到

**原因**: Webhook URL配置错误或无法访问

**解决**:
1. 本地测试使用ngrok:
   ```bash
   ngrok http 8000
   ```
2. 在Lean Portal配置webhook URL:
   ```
   https://your-ngrok-url.ngrok.io/api/webhooks/lean
   ```
3. 或使用webhook.site测试

### 问题3: OAuth认证失败

**原因**: .env文件缺失或配置错误

**解决**:
1. 确保创建了`.env`文件（参考`CREATE_ENV_FILE.txt`）
2. 运行OAuth测试:
   ```bash
   python test_oauth_fix.py
   ```

---

## 📚 参考资源

### Lean官方文档
- [创建银行连接](https://docs.leantech.me/docs/creating-a-bank-connection)
- [创建Customer](https://docs.leantech.me/docs/creating-a-customer)
- [LinkSDK Web](https://docs.leantech.me/docs/web)
- [Webhooks](https://docs.leantech.me/docs/webhooks)

### 项目文档
- `OAUTH_FIX_COMPLETE.md` - OAuth修复完成报告
- `HOW_TO_CONNECT_BANK.md` - 银行连接指南（旧版）
- `PROJECT_SUMMARY.md` - 项目总体概述
- `.cursor/scratchpad.md` - 开发进度追踪

---

## ✅ 验证清单

连接成功的标志:

- [ ] Customer创建成功，获得customer_id
- [ ] Lean Connect弹窗正常打开
- [ ] 使用测试凭证成功登录Mock Bank
- [ ] 前端收到SUCCESS回调
- [ ] 后端收到entity.created webhook
- [ ] 可以查询到Entity列表
- [ ] 可以获取账户信息
- [ ] 可以获取交易记录

---

## 🎯 下一步

连接成功后，您可以:

1. **获取账户数据**:
   - 账户列表: `/api/accounts/{customer_id}`
   - 账户余额: `/api/balance/{customer_id}/{account_id}`
   - 交易记录: `/api/transactions/{customer_id}`

2. **数据分析**:
   - 交易分类
   - 收支统计
   - 财务报告

3. **支付功能**:
   - 参考 [Lean Payments API](https://docs.leantech.me/docs/getting-started-with-payments)

---

**实现完成时间**: 2025-10-06  
**基于**: Lean Official Documentation v2.0-UAE  
**状态**: ✅ Ready for Testing

---

**如有问题，请参考官方文档或联系Lean支持团队！** 🚀

