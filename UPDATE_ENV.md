# 🔐 更新 .env 文件

## ✅ 已验证的正确凭证

根据OAuth测试，以下凭证已验证有效：

```env
LEAN_APP_ID=826e0733-718b-473a-a563-fa5b7965604b
LEAN_CLIENT_SECRET=38323665303733332d373138622d3437
LEAN_BASE_URL=https://sandbox.leantech.me
LEAN_AUTH_URL=https://auth.sandbox.leantech.me/oauth2/token
```

---

## 📝 完整的 .env 文件内容

请确保您的 `.env` 文件包含以下内容：

```env
# Lean API 配置
LEAN_APP_ID=826e0733-718b-473a-a563-fa5b7965604b
LEAN_CLIENT_SECRET=38323665303733332d373138622d3437
LEAN_BASE_URL=https://sandbox.leantech.me
LEAN_AUTH_URL=https://auth.sandbox.leantech.me/oauth2/token

# 数据库配置
DATABASE_URL=sqlite:///./lean_data.db

# 应用配置
DEBUG=true
LOG_LEVEL=INFO
```

---

## 🔍 验证步骤

### 1. 检查现有 .env 文件

```bash
cat .env
```

### 2. 如果不存在或内容不正确，创建/更新

```bash
# Windows (PowerShell)
@"
LEAN_APP_ID=826e0733-718b-473a-a563-fa5b7965604b
LEAN_CLIENT_SECRET=38323665303733332d373138622d3437
LEAN_BASE_URL=https://sandbox.leantech.me
LEAN_AUTH_URL=https://auth.sandbox.leantech.me/oauth2/token
DATABASE_URL=sqlite:///./lean_data.db
DEBUG=true
LOG_LEVEL=INFO
"@ | Out-File -Encoding utf8 .env
```

### 3. 重启FastAPI服务器

```bash
# 停止现有服务器 (Ctrl+C)
# 然后重新启动
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

---

## ✅ 验证配置已生效

运行测试脚本：

```bash
python test_portal_config.py
```

应该看到：
```
✅ Customer created: [UUID]
✅ Config obtained
✅ app_token 是 App ID (UUID格式) - 正确！
```

---

## 🎯 下一步

配置更新后：

1. ✅ 后端OAuth认证已验证
2. ✅ 可以继续测试银行连接
3. ✅ SDK配置正确（使用App ID作为app_token）
4. ⚠️ 仍需解决SDK的React Error #40

---

**记得重启服务器以加载新的环境变量！** 🔄

