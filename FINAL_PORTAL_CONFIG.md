# 🔍 Lean Portal配置问题分析

## ❌ 当前问题

SDK返回401错误，原因：
```
GET https://link.sandbox.leantech.me/link/v1/security/public-key/{整个JWT token}
```

SDK把JWT token当作App ID使用了！

## 📋 根本原因

根据你提供的文档和Portal示例：

### ✅ Portal中正确的配置
```javascript
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // ← 这是App ID，不是access token！
  customer_id: 'customer_id',
  permissions: ["identity","accounts","transactions","balance"],
  sandbox: true
})
```

### ❌ 我们错误的配置
```javascript
Lean.connect({
  app_token: 'eyJraWQi...',  // ← 这是JWT token，Portal不接受！
  ...
})
```

## 💡 问题根源

**Portal (dev.leantech.me) 和 SDK集成的认证方式不同：**

| 环境 | app_token参数 | 说明 |
|------|--------------|------|
| **Portal** | App ID (826e0733-...) | Portal自己处理OAuth |
| **你的前端** | JWT Access Token | 需要后端先获取token |

## ✅ 解决方案

### 方案1: 在Portal测试 (推荐)

**使用App ID直接测试：**

```javascript
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // ✅ App ID
  customer_id: '1681c34c-a895-41af-9110-e24b278fd659',
  permissions: ["identity","accounts","transactions","balance"],
  sandbox: true,
  callback: function(response) {
    if (response.status === 'SUCCESS') {
      alert('Entity ID: ' + response.entity_id);
    }
  }
})
```

### 方案2: 使用后端API创建Entity

由于SDK有问题，直接使用后端API：

```bash
# 1. 启动后端服务器
python -m uvicorn app.main:app --port 8000

# 2. 测试连接
curl http://localhost:8000/api/customers/1681c34c-a895-41af-9110-e24b278fd659/connect-config
```

## 🎯 立即行动

### 选项A: Portal测试 (最简单)

1. 访问 https://dev.leantech.me
2. 按F12打开控制台
3. 粘贴方案1的代码（使用App ID）
4. 选择 Lean Mock Bank
5. 登录: sanakemmer9923 / zLJxcoBq
6. 获取Entity ID

### 选项B: 跳过SDK，直接测试API

由于SDK持续有问题，建议：
1. 放弃前端SDK集成
2. 使用后端API完成所有操作
3. 通过Portal手动连接获取Entity ID
4. 使用Entity ID测试数据API

## 📊 当前状态总结

| 组件 | 状态 | 备注 |
|------|------|------|
| OAuth认证 | ✅ | 100%工作 |
| Customer创建 | ✅ | API成功 |
| Token生成 | ✅ | API/Customer token都可以 |
| 后端API | ✅ | 全部正常 |
| Portal SDK | ❌ | 持续401错误 |
| 前端SDK | ❌ | React Error #40 |

## 💡 最终建议

**放弃SDK，使用纯API方案：**

1. ✅ 用户注册 → 后端创建Customer
2. ✅ 需要连接银行 → 在Portal手动连接（或引导用户）
3. ✅ 获取数据 → 使用后端Data API
4. ✅ Webhook → 后端接收entity.created事件

这样可以：
- 绕过SDK的所有问题
- 更好的安全性（token不暴露给前端）
- 更容易调试和维护
- 完全控制整个流程
