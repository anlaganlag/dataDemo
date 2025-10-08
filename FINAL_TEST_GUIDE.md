# 🎯 最终测试指南 - Portal配置版本

## ✅ 重大更新

根据Lean Developer Portal的官方配置，我们已完成以下修改：

### 🔧 配置简化

**之前（❌ 错误）**:
```javascript
Lean.connect({
  app_token: config.app_id,        // App ID
  access_token: "eyJraWQi...",     // OAuth token
  customer_id: customerId,
  // ...
});
```

**现在（✅ 正确）**:
```javascript
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // 直接使用App ID
  customer_id: customerId,
  permissions: ["identity", "accounts", "transactions", "balance"],
  sandbox: true,
  // ...
});
```

---

## 🧪 测试选项

### 选项 1: 简化测试页面（推荐开始）

**文件**: `public/test-portal-exact.html`

**访问**:
```
http://127.0.0.1:8000/test-portal-exact.html
```

**优点**:
- ✅ 最简化的代码
- ✅ 完全按照Portal配置
- ✅ 便于调试

**步骤**:
1. 点击"创建Customer"
2. 点击"使用Portal配置连接银行"
3. 在弹窗中选择 **Lean Mock Bank**
4. 使用测试凭证登录

---

### 选项 2: 完整功能页面

**文件**: `public/bank-connect.html`

**访问**:
```
http://127.0.0.1:8000/bank-connect.html
```

**优点**:
- ✅ 完整的UI
- ✅ Entity查询功能
- ✅ 完整的错误处理

**步骤**:
1. 步骤1: 创建Customer
2. 步骤2: 连接银行
3. 步骤3: 查看连接的银行

---

## 🔑 测试凭证

在Lean Connect界面中使用：

- **Bank**: Lean Mock Bank
- **Username**: `sanakemmer9923`
- **Password**: `zLJxcoBq`

---

## 📋 预期结果

### 1. Customer创建 ✅
```json
{
  "customer_id": "d0aae39e-b335-4e3e-8956-3c0338abc8d7",
  "app_user_id": "user_xyz123"
}
```

### 2. 配置获取 ✅
```json
{
  "app_token": "826e0733-718b-473a-a563-fa5b7965604b",
  "customer_id": "d0aae39e-b335-4e3e-8956-3c0338abc8d7",
  "permissions": ["identity", "accounts", "balance", "transactions"],
  "sandbox": true
}
```

### 3. SDK调用 ✅

**控制台输出**:
```
✅ Lean SDK loaded successfully
✅ Config loaded: {app_token: "826e0733-...", ...}
📋 App Token (App ID): 826e0733-718b-473a-a563-fa5b7965604b
📋 Permissions: ["identity", "accounts", "balance", "transactions"]
🚀 Calling Lean.connect() with config: {...}
```

**预期行为**:
- ✅ 打开Lean Connect弹窗/页面
- ✅ 显示银行列表
- ✅ 可以选择Lean Mock Bank
- ✅ 可以输入测试凭证

### 4. 连接成功 ✅

**前端回调**:
```javascript
{
  status: "SUCCESS",
  message: "Entity created successfully"
}
```

**后端Webhook**（FastAPI日志）:
```
📬 Webhook received: entity.created
✅ Entity created successfully!
   Entity ID: entity_xxx-xxx-xxx
   Customer ID: d0aae39e-b335-4e3e-8956-3c0338abc8d7
   Bank: Lean Mock Bank
```

---

## 🐛 故障排除

### 问题 1: SDK未加载

**症状**: `Lean is not defined`

**解决**:
- 硬刷新页面 (Ctrl+Shift+R)
- 检查浏览器控制台
- 查看是否有CORS错误
- 尝试使用其他浏览器

### 问题 2: React Error #40

**症状**: "Target container is not a DOM element"

**说明**: 这可能是SDK的已知问题

**下一步**: 
1. 确认后端集成正常（运行 `python test_portal_config.py`）
2. 尝试Portal手动连接
3. 如果持续出现，联系Lean支持

### 问题 3: 401 Unauthorized

**如果还出现401错误**:

检查错误详情：
```javascript
// 查看Network标签中的请求
GET https://link.sandbox.leantech.me/link/v1/application
GET https://link.sandbox.leantech.me/limits/v1/entity
```

**可能原因**:
- SDK需要额外的token
- Portal配置与实际API需求不匹配
- 需要联系Lean支持确认

---

## 🧪 后端验证测试

在测试前端之前，先验证后端：

```bash
python test_portal_config.py
```

**预期输出**:
```
✅ app_token 是 App ID (UUID格式) - 正确！
   App ID: 826e0733-718b-473a-a563-fa5b7965604b
```

---

## 📊 测试矩阵

| 测试项 | 预期结果 | 实际结果 | 状态 |
|--------|----------|----------|------|
| 后端: Customer创建 | 200 OK | | |
| 后端: 配置端点 | 返回App ID | | |
| 前端: SDK加载 | `typeof Lean === 'object'` | | |
| 前端: SDK调用 | 无错误 | | |
| 前端: 弹窗显示 | 打开Lean Connect | | |
| 集成: 银行选择 | 显示Lean Mock Bank | | |
| 集成: 登录 | 接受测试凭证 | | |
| 集成: Webhook | 收到entity.created | | |

---

## 📝 测试日志模板

复制此模板记录测试结果：

```markdown
## 测试日期: [YYYY-MM-DD HH:MM]

### 环境
- 浏览器: [Chrome/Firefox/Edge + 版本]
- 操作系统: [Windows/Mac/Linux]
- 测试页面: [test-portal-exact.html / bank-connect.html]

### 步骤1: Customer创建
- [ ] 成功
- [ ] 失败
- 错误信息: 

### 步骤2: SDK加载
- [ ] 成功
- [ ] 失败
- Console输出: 

### 步骤3: SDK调用
- [ ] 成功 - 弹窗打开
- [ ] 失败 - React Error #40
- [ ] 失败 - 其他错误
- 错误详情: 

### 步骤4: 银行连接
- [ ] 显示银行列表
- [ ] 成功登录
- [ ] 接收到Webhook
- 备注: 

### 总结
- 集成状态: [✅ 成功 / ⚠️ 部分成功 / ❌ 失败]
- 下一步: 
```

---

## 🚀 快速开始（3分钟测试）

### 终端1: 启动后端
```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### 终端2: 验证配置
```bash
python test_portal_config.py
```

### 浏览器: 测试前端
```
http://127.0.0.1:8000/test-portal-exact.html
```

1. 创建Customer ✅
2. 连接银行 ✅
3. 完成登录 ✅

---

## 📧 如果仍然失败

如果在使用Portal配置后仍然出现问题：

### 准备支持邮件

1. **运行诊断**:
   ```bash
   python test_portal_config.py > test_results.txt
   ```

2. **截图**:
   - Console输出
   - Network标签（401错误）
   - 错误弹窗

3. **使用模板**: `LEAN_SUPPORT_EMAIL.md`

4. **关键信息**:
   ```
   我正在使用Portal提供的官方配置：
   https://dev.leantech.me/id/826e0733-718b-473a-a563-fa5b7965604b
   
   配置完全一致：
   app_token: '826e0733-718b-473a-a563-fa5b7965604b'
   
   但仍然出现 [具体错误]
   ```

---

## 🎯 成功标准

**最小成功标准** (MVP):
- ✅ Customer创建成功
- ✅ SDK加载成功
- ✅ Lean.connect()调用成功（无报错）
- ✅ 显示银行选择界面

**完整成功标准**:
- ✅ 以上所有
- ✅ 银行登录成功
- ✅ Entity创建成功
- ✅ Webhook接收成功
- ✅ 数据查询成功

---

## 📚 相关文档

- `PORTAL_CONFIG_DISCOVERY.md` - Portal配置发现过程
- `LEAN_SUPPORT_EMAIL.md` - 支持邮件模板
- `test_portal_connection.md` - Portal手动测试指南

---

**祝测试顺利！** 🚀

如有任何问题，请参考上述故障排除部分或准备支持邮件。

