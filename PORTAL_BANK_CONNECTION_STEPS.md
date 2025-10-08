# 🎯 Portal正确的Bank Connection步骤

## ❌ 你当前的位置 (错误)

你点击了 **"Add test users"** 按钮,这个是:
- ❌ **创建新的测试用户凭证**
- ❌ 不是连接银行到你的Customer

这个弹窗只是让你创建更多测试账户凭证,不是我们需要的!

---

## ✅ 正确的操作方式

### 方法1: 使用Link图标 (推荐)

在你的截图中,每个测试用户右侧有几个图标:

```
Username          Password      Link  Reconnect  Create Payment
sanakemmer9923    zLJxcoBq      🔗    N/A        🔧  ⚡
```

**操作步骤**:

1. **关闭当前弹窗** (点击 X)

2. **点击Link图标** 🔗
   - 在第一行 sanakemmer9923 右侧
   - Link列下的链接图标

3. **会打开一个新页面或弹窗**
   - 可能要求输入Customer ID
   - 或直接进入银行连接流程

4. **输入你的Customer信息**:
   ```
   Customer ID: 46340375-ec7b-46c3-a5b3-e7be51804358
   或
   App User ID: test0
   ```

5. **使用测试凭证登录**:
   ```
   Username: sanakemmer9923
   Password: zLJxcoBq
   ```

6. **完成授权流程**

---

### 方法2: 查找Bank Connections页面

在左侧菜单中寻找:

1. **"Bank connections"** 菜单项
   - 可能在Integration下面
   - 或作为独立菜单

2. **点击进入后**:
   - 查找 "Add connection" 或 "Connect bank" 按钮
   - 选择Customer
   - 选择Bank: Lean Mock Bank
   - 选择Test User: sanakemmer9923

---

### 方法3: 使用Customers页面

1. **在左侧菜单找到 "Customers"**

2. **搜索或找到你的Customer**:
   - Customer ID: 46340375-ec7b-46c3-a5b3-e7be51404358
   - App User ID: test0

3. **点击进入Customer详情**

4. **查找 "Connect bank" 或 "Add bank connection" 按钮**

5. **选择**:
   - Bank: Lean Mock Bank (LEAN_MB1_SAU)
   - Test User: sanakemmer9923

---

## 🔍 关键识别

### 你需要找的是:
✅ "Connect bank" 按钮
✅ "Add bank connection" 按钮  
✅ Link图标 🔗 (在test user列表中)
✅ Customer详情页中的连接选项

### 不是:
❌ "Add test users" (创建测试凭证)
❌ "Create new test users" (你现在的弹窗)

---

## 📸 下一步

**请尝试**:

1. **关闭当前弹窗**

2. **点击test user列表中的Link图标** 🔗
   - 在sanakemmer9923那一行

3. **或者在左侧菜单寻找**:
   - "Bank connections"
   - "Customers" → 找到你的customer → 连接选项

4. **截图给我看**:
   - Link图标点击后的页面
   - 或Bank connections页面
   - 或Customer详情页

---

## 💡 理解概念

```
Integration页面的Test Users列表
    ↓
显示所有可用的测试银行账户
    ↓
点击Link图标 🔗
    ↓
将这个测试账户连接到你的Customer
    ↓
完成银行连接!
```

**现在试试点击Link图标 🔗 吧!**
