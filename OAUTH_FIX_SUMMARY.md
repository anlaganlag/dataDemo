# OAuth认证修复总结

## 🎯 问题描述

原有代码使用了**错误的OAuth认证方法**，导致与Lean API官方文档不一致。

### 原始代码 (错误)
```python
# 使用HTTP Basic Authentication
response = await self.client.post(
    auth_url,
    auth=(app_id, client_secret),  # ❌ 错误方法
    data={"grant_type": "client_credentials", "scope": "api"}
)
```

### 官方要求 (正确)
```bash
curl -X POST 'https://auth.sandbox.leantech.me/oauth2/token' \
  --header 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode 'client_id=...' \
  --data-urlencode 'client_secret=...' \
  --data-urlencode 'grant_type=client_credentials' \
  --data-urlencode 'scope=api'
```

---

## ✅ 已完成的修复

### 1. 修复 `app/lean_client.py`

**文件**: `app/lean_client.py`  
**行号**: 第15-48行  
**修改内容**:

```python
async def get_access_token(self) -> str:
    """Get or refresh access token"""
    # Check if token is still valid
    if self.access_token and self.token_expires_at:
        if datetime.utcnow() < self.token_expires_at - timedelta(minutes=5):
            return self.access_token
    
    # Request new token using client_credentials grant
    auth_url = f"{self.settings.lean_auth_url}/oauth2/token"
    
    # ✅ 使用表单数据，包含 client_id 和 client_secret
    payload = {
        "client_id": self.settings.lean_app_id,
        "client_secret": self.settings.lean_client_secret,
        "grant_type": "client_credentials",
        "scope": "api"
    }
    
    # ✅ 移除 auth= 参数，直接发送表单数据
    response = await self.client.post(
        auth_url,
        data=payload,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    response.raise_for_status()
    token_data = response.json()
    
    self.access_token = token_data["access_token"]
    expires_in = token_data.get("expires_in", 3600)
    self.token_expires_at = datetime.utcnow() + timedelta(seconds=expires_in)
    
    print(f"✅ OAuth token obtained, expires in {expires_in}s")
    
    return self.access_token
```

**关键变化**:
- ❌ 移除: `auth=(app_id, secret)` 
- ✅ 添加: `"client_id"` 和 `"client_secret"` 到payload
- ✅ 保留: `"grant_type"` 和 `"scope"` 在payload中

---

### 2. 同步修复 `create_customer.py`

**文件**: `create_customer.py`  
**行号**: 第13-25行  
**修改内容**:

```python
# Step 1: Get token
print("🔐 Getting access token...")
token_payload = {
    "client_id": settings.lean_app_id,
    "client_secret": settings.lean_client_secret,
    "grant_type": "client_credentials",
    "scope": "api"
}
token_response = await client.post(
    auth_url,
    data=token_payload,
    headers={"Content-Type": "application/x-www-form-urlencoded"}
)
```

---

### 3. 创建测试脚本

**新文件**: `test_oauth_fix.py`

完整的OAuth认证测试脚本，包括:
- ✅ Token获取测试
- ✅ Token信息显示
- ✅ Token有效性验证
- ✅ 详细的调试输出

---

### 4. 创建环境配置说明

**新文件**: `CREATE_ENV_FILE.txt`

包含完整的`.env`文件内容和创建方法。

---

## 🧪 测试结果

运行测试命令:
```bash
python test_oauth_fix.py
```

### 成功输出:
```
============================================================
🧪 测试Lean API OAuth认证
============================================================

📋 配置信息:
   App ID: 826e0733-718b-473a-a563-fa5b7965604b
   Auth URL: https://auth.sandbox.leantech.me

🔐 请求OAuth token...
   方法: POST
   URL: https://auth.sandbox.leantech.me/oauth2/token
   认证方式: 表单数据 (client_id + client_secret)

📡 响应:
   状态码: 200
   ✅ 认证成功!

🎫 Token信息:
   Token类型: Bearer
   有效期: 3599秒 (60.0分钟)
   Scope: api
   Token长度: 1131 字符
   Token开头: eyJraWQiOiJlMjY0N2NiYS0xZGVjLTRlMDAtODhlYS03MTk2ND...

============================================================
✅ OAuth认证测试完成 - 一切正常!
============================================================
```

### 关键指标:
| 指标 | 结果 | 状态 |
|------|------|------|
| HTTP状态码 | 200 | ✅ |
| Token类型 | Bearer | ✅ |
| 有效期 | 3599秒 (60分钟) | ✅ |
| Scope | api | ✅ |
| Token格式 | JWT (1131字符) | ✅ |

---

## 📋 受影响的文件

### 已修改:
1. ✅ `app/lean_client.py` - 核心OAuth客户端
2. ✅ `create_customer.py` - 客户创建脚本
3. ✅ `.cursor/scratchpad.md` - 项目进度追踪

### 新创建:
1. ✅ `test_oauth_fix.py` - OAuth测试脚本
2. ✅ `CREATE_ENV_FILE.txt` - 环境配置说明
3. ✅ `OAUTH_FIX_SUMMARY.md` - 本文档

### 需要用户创建:
1. ⚠️ `.env` - 环境变量文件 (参考CREATE_ENV_FILE.txt)

---

## 🚀 下一步操作

### 1. 创建 .env 文件 (必需)

查看 `CREATE_ENV_FILE.txt` 获取详细说明。

快速创建（PowerShell）:
```powershell
@"
LEAN_APP_ID=826e0733-718b-473a-a563-fa5b7965604b
LEAN_CLIENT_SECRET=38323665303733332d373138622d3437
LEAN_API_BASE_URL=https://sandbox.leantech.me
LEAN_AUTH_URL=https://auth.sandbox.leantech.me
WEBHOOK_URL=https://hookb.in/G90DJjEzW2UE2xPP2BKa
DATABASE_URL=sqlite:///./lean_data.db
"@ | Out-File -FilePath .env -Encoding utf8
```

### 2. 启动FastAPI服务

```bash
uvicorn app.main:app --reload
```

访问: http://127.0.0.1:8000/docs

### 3. 测试API端点

#### 测试已有Customer (需要先在Portal连接银行):
```bash
# 账户查询
curl "http://127.0.0.1:8000/api/accounts/46340375-ec7b-46c3-a5b3-e7be51804358"

# 交易查询
curl "http://127.0.0.1:8000/api/transactions/46340375-ec7b-46c3-a5b3-e7be51804358"
```

#### 创建新Customer:
```bash
python create_customer.py
```

### 4. 连接银行账户

如果API返回404，说明Customer还没有连接银行。

参考: `HOW_TO_CONNECT_BANK.md` 了解如何通过Developer Portal连接。

---

## 🔍 技术细节

### HTTP Basic Auth vs Form Data

**HTTP Basic Auth** (错误方法):
```
Authorization: Basic base64(client_id:client_secret)
Body: grant_type=client_credentials&scope=api
```

**Form Data** (正确方法):
```
Content-Type: application/x-www-form-urlencoded
Body: client_id=...&client_secret=...&grant_type=client_credentials&scope=api
```

Lean API使用后者！

### 为什么原来的代码可能"工作"？

某些OAuth服务器同时支持两种方法，但Lean API严格要求使用Form Data方式。

---

## 📚 相关文档

- `PROJECT_SUMMARY.md` - 项目总体概述
- `HOW_TO_CONNECT_BANK.md` - 银行连接指南
- `TESTING_GUIDE.md` - 测试指南
- `README_SETUP.md` - 快速启动说明
- `.cursor/scratchpad.md` - 详细的任务追踪

---

## ✅ 验证清单

在继续之前，确保:

- [x] `app/lean_client.py` 已修复
- [x] `create_customer.py` 已修复
- [x] `test_oauth_fix.py` 测试通过
- [ ] `.env` 文件已创建
- [ ] FastAPI服务可以启动
- [ ] API端点正常响应

---

**修复完成时间**: 2025-10-06  
**修复状态**: ✅ 成功  
**测试状态**: ✅ 通过  

---

## 💡 经验教训

1. **始终参考官方文档**: API文档中的curl命令是最可靠的实现参考
2. **区分认证方法**: HTTP Basic Auth ≠ Form Data，要精确匹配API要求
3. **创建测试脚本**: 独立的测试脚本便于快速验证修复效果
4. **详细的调试输出**: Token有效期、类型等信息有助于诊断问题
5. **同步更新所有脚本**: 确保整个代码库使用一致的认证方法

---

**如有问题，请查看 `.cursor/scratchpad.md` 的 "Executor's Feedback" 部分。**

