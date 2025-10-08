# Lean Technologies MVP Demo

一个最简单的 Lean Technologies Open Finance API 演示项目，实现银行账户连接和余额查看功能。

## 功能特性

✅ 银行账户安全连接
✅ 实时余额查询
✅ 账户信息展示
✅ Webhook 事件接收

## 技术栈

- **前端**: HTML + JavaScript + Lean LinkSDK
- **后端**: Node.js + Express
- **API**: Lean Technologies Open Finance API

## 快速开始

### 1. 安装依赖

```bash
npm install
```

### 2. 配置 API Token

1. 访问 [Lean Technologies](https://www.leantech.me/uae) 注册账户
2. 在控制台获取 `APP_TOKEN`
3. 复制 `.env.example` 为 `.env`
4. 填入你的 token：

```env
LEAN_APP_TOKEN=your_app_token_here
```

### 3. 启动服务器

```bash
npm start
```

### 4. 访问应用

打开浏览器访问: http://localhost:3000

## 项目结构

```
lean/
├── server.js              # 后端服务器
├── public/
│   └── index.html        # 前端页面
├── package.json          # 项目配置
├── .env                  # 环境变量（需自行创建）
└── README.md            # 项目说明
```

## API 端点

- `GET /` - 前端页面
- `POST /api/create-customer` - 创建 Lean 客户
- `GET /api/accounts/:customerId` - 获取账户信息
- `POST /webhook` - 接收 Lean webhook 事件

## 使用说明

1. 点击"连接银行账户"按钮
2. 在弹出窗口中选择银行（沙盒模式）
3. 输入测试凭证完成连接
4. 查看账户余额和信息

## Webhook 配置

在 Lean 控制台配置 Webhook URL:
```
http://your-domain.com/webhook
```

支持的事件：
- `ACCOUNT_CONNECTED` - 账户连接成功
- `DATA_RETRIEVED` - 数据获取成功

## 注意事项

⚠️ 这是一个演示项目，用于学习和测试
⚠️ 生产环境需要添加：
- 用户认证和授权
- 数据库存储
- 错误处理和日志
- HTTPS 加密
- Token 安全管理

## 下一步扩展

- [ ] 添加交易历史查询
- [ ] 实现支付功能
- [ ] 财务分析和可视化
- [ ] 用户身份验证
- [ ] 数据持久化存储

## 相关资源

- [Lean Technologies 官网](https://www.leantech.me/uae)
- [API 文档](https://docs.leantech.me/)
- [LinkSDK 文档](https://docs.leantech.me/docs/link-sdk)

## License

MIT
