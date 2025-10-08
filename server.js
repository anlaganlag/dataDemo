const express = require('express');
const axios = require('axios');
require('dotenv').config();

const app = express();
const PORT = 3000;

// 中间件
app.use(express.json());
app.use(express.static('public'));

// Lean OAuth2 配置
const LEAN_CLIENT_ID = process.env.LEAN_CLIENT_ID;
const LEAN_CLIENT_SECRET = process.env.LEAN_CLIENT_SECRET;
const LEAN_AUTH_URL = process.env.LEAN_AUTH_URL || 'https://auth.sandbox.leantech.me/oauth2/token';
const LEAN_API_URL = process.env.LEAN_API_URL || 'https://sandbox.leantech.me';

// 缓存 access token
let accessToken = null;
let tokenExpiry = null;

// 获取 OAuth2 Access Token
async function getAccessToken() {
    // 如果 token 还有效，直接返回
    if (accessToken && tokenExpiry && Date.now() < tokenExpiry) {
        return accessToken;
    }

    try {
        const params = new URLSearchParams();
        params.append('client_id', LEAN_CLIENT_ID);
        params.append('client_secret', LEAN_CLIENT_SECRET);
        params.append('grant_type', 'client_credentials');
        params.append('scope', 'api');

        const response = await axios.post(LEAN_AUTH_URL, params.toString(), {
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            }
        });

        accessToken = response.data.access_token;
        // 提前 5 分钟过期，避免边界情况
        tokenExpiry = Date.now() + (response.data.expires_in - 300) * 1000;

        console.log('✅ OAuth2 Token 获取成功');
        return accessToken;
    } catch (error) {
        console.error('❌ 获取 Access Token 失败:', error.response?.data || error.message);
        throw new Error('认证失败');
    }
}

// 首页
app.get('/', (req, res) => {
    res.sendFile(__dirname + '/public/index.html');
});

// 获取 App Token (用于前端 LinkSDK)
app.get('/api/app-token', async (req, res) => {
    try {
        const token = await getAccessToken();
        res.json({ app_token: token });
    } catch (error) {
        res.status(500).json({ error: '获取 token 失败' });
    }
});

// 创建客户
app.post('/api/create-customer', async (req, res) => {
    try {
        const token = await getAccessToken();

        const response = await axios.post(
            `${LEAN_API_URL}/customers/v1`,
            {},
            {
                headers: {
                    'Authorization': `Bearer ${token}`,
                    'Content-Type': 'application/json'
                }
            }
        );
        res.json(response.data);
    } catch (error) {
        console.error('创建客户失败:', error.response?.data || error.message);
        res.status(500).json({ error: '创建客户失败', details: error.response?.data });
    }
});

// 获取账户信息
app.get('/api/accounts/:customerId', async (req, res) => {
    try {
        const token = await getAccessToken();

        const response = await axios.get(
            `${LEAN_API_URL}/data/v1/accounts`,
            {
                headers: {
                    'Authorization': `Bearer ${token}`
                },
                params: {
                    customer_id: req.params.customerId
                }
            }
        );
        res.json(response.data);
    } catch (error) {
        console.error('获取账户信息失败:', error.response?.data || error.message);
        res.status(500).json({ error: '获取账户信息失败', details: error.response?.data });
    }
});

// Webhook接收器
app.post('/webhook', (req, res) => {
    console.log('收到Lean Webhook:', JSON.stringify(req.body, null, 2));

    const { event_type, payload } = req.body;

    switch(event_type) {
        case 'ACCOUNT_CONNECTED':
            console.log('账户连接成功:', payload);
            break;
        case 'DATA_RETRIEVED':
            console.log('数据获取成功:', payload);
            break;
        default:
            console.log('未知事件类型:', event_type);
    }

    res.sendStatus(200);
});

// 启动服务器
app.listen(PORT, async () => {
    console.log(`\n🚀 服务器运行在 http://localhost:${PORT}`);
    console.log(`📋 Client ID: ${LEAN_CLIENT_ID}`);
    console.log(`🔗 API URL: ${LEAN_API_URL}\n`);

    // 启动时测试认证
    try {
        await getAccessToken();
        console.log('✅ OAuth2 认证成功，服务器已就绪！\n');
    } catch (error) {
        console.error('❌ OAuth2 认证失败，请检查配置！\n');
    }
});
