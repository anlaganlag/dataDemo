# 🔧 Lean SDK加载问题修复

## 问题描述

点击"连接银行"按钮时出现错误：
```
❌ 连接失败
Lean is not defined
ReferenceError: Lean is not defined
```

**原因**: Lean LinkSDK的JavaScript库未能正确加载

---

## ✅ 已完成的修复

在 `public/bank-connect.html` 中添加了：

### 1. SDK加载检查
```javascript
// 页面加载完成后检查SDK
window.addEventListener('load', function() {
    if (typeof Lean !== 'undefined') {
        console.log('✅ Lean SDK loaded successfully');
    } else {
        console.error('❌ Lean SDK failed to load');
        // 尝试备用CDN
    }
});
```

### 2. 连接前验证
```javascript
// 在调用Lean.connect()之前检查
if (typeof Lean === 'undefined') {
    alert('❌ Lean SDK未加载，请刷新页面重试！');
    return;
}
```

### 3. 自动重试机制
如果主CDN加载失败，会自动尝试备用CDN。

---

## 🚀 立即操作

### 1️⃣ 刷新浏览器页面

按 **Ctrl+Shift+R** (硬刷新) 或：
1. 按 **F12** 打开开发者工具
2. 右键点击刷新按钮
3. 选择"清空缓存并硬性重新加载"

### 2️⃣ 检查控制台

打开浏览器开发者工具 (F12) → **Console** 标签

**应该看到**:
```
✅ Lean SDK loaded successfully
✅ Customer created: {...}
✅ Config loaded: {...}
```

**如果看到错误**:
```
❌ Lean SDK failed to load
Trying alternative CDN...
```

这表示CDN访问有问题。

---

## 🔍 故障排查

### 方法1: 检查网络连接

在浏览器开发者工具 (F12) → **Network** 标签:

1. 刷新页面
2. 查找 `lean-sdk.js`
3. 检查状态:
   - ✅ **200 OK** = 正常加载
   - ❌ **Failed** = 网络问题
   - ❌ **CORS Error** = 跨域问题

### 方法2: 手动测试CDN

在浏览器中直接访问:
```
https://cdn.leantech.me/link/sdk/web/v2/stable/lean-sdk.js
```

**应该看到**: JavaScript代码内容

### 方法3: 使用本地SDK（备用方案）

如果CDN始终无法访问，可以下载SDK到本地：

1. 下载SDK文件
2. 放到 `public/` 目录
3. 修改HTML:
   ```html
   <script src="/lean-sdk.js"></script>
   ```

---

## 🧪 测试步骤

### 1. 刷新页面后检查控制台

```javascript
// 在浏览器控制台输入:
typeof Lean

// 预期输出:
"object"  ✅ 正常

// 如果输出:
"undefined"  ❌ 未加载
```

### 2. 检查Lean对象的方法

```javascript
// 在浏览器控制台输入:
Lean.connect

// 预期输出:
ƒ connect(config) { ... }  ✅ 正常
```

### 3. 完整测试流程

1. **刷新页面** → 看到"✅ Lean SDK loaded successfully"
2. **创建Customer** → 获得Customer ID
3. **点击连接银行** → Lean Connect弹窗打开 ✅

---

## 🌐 可能的网络问题

### 如果CDN无法访问

**原因可能是**:
- 🔒 公司防火墙阻止
- 🌍 地区网络限制
- 🚫 广告拦截器干扰
- ⚠️ DNS解析问题

**解决方案**:
1. 检查防火墙设置
2. 尝试使用VPN
3. 关闭广告拦截器
4. 使用移动热点测试
5. 下载SDK到本地（见上方）

---

## 📝 完整的测试清单

刷新页面后，按顺序检查：

- [ ] 打开开发者工具 (F12)
- [ ] 刷新页面 (Ctrl+Shift+R)
- [ ] Console标签显示"✅ Lean SDK loaded successfully"
- [ ] Network标签中lean-sdk.js显示200 OK
- [ ] 在Console输入 `typeof Lean` 返回 "object"
- [ ] 点击"创建Customer"成功
- [ ] 点击"连接银行"弹出Lean Connect ✅

---

## 🔄 备用方案：本地SDK

如果CDN持续无法访问，使用本地SDK：

### 1. 下载SDK
```bash
# 在项目目录执行
curl -o public/lean-sdk.js https://cdn.leantech.me/link/sdk/web/v2/stable/lean-sdk.js
```

### 2. 修改HTML
```html
<!-- 改为本地路径 -->
<script src="lean-sdk.js"></script>
```

### 3. 测试
刷新页面，SDK应该从本地加载。

---

## ✅ 验证修复

**成功的标志**:

1. ✅ 控制台显示 "Lean SDK loaded successfully"
2. ✅ `typeof Lean` 返回 "object"
3. ✅ 点击"连接银行"没有"Lean is not defined"错误
4. ✅ Lean Connect弹窗正常打开

---

**现在刷新页面并查看控制台输出！** 🚀

如果还有问题，请告诉我控制台显示的具体错误信息。

