// ========================================
// Lean.connect() 配置 - 立即可用
// ========================================
// 生成时间: 2025-10-07
// Customer ID: 1681c34c-a895-41af-9110-e24b278fd659
// Token有效期: 3599秒 (约1小时)
// ========================================

Lean.connect({
  app_token: 'eyJraWQiOiJlMjY0N2NiYS0xZGVjLTRlMDAtODhlYS03MTk2NDQ4MGNkNjYiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIiLCJhdWQiOiJodHRwczovL2xpbmsuc2FuZGJveC5sZWFudGVjaC5tZSIsIm5iZiI6MTc1OTgwODAyMCwic2NvcGUiOlsiY3VzdG9tZXIucmVhZCIsImJlbmVmaWNpYXJ5LndyaXRlIiwicGF5bWVudC53cml0ZSIsInBheW1lbnQucmVhZCIsImRlc3RpbmF0aW9uLnJlYWQiLCJjb25uZWN0LndyaXRlIiwiY29ubmVjdC5yZWFkIiwiYXBwbGljYXRpb24ucmVhZCIsImJhbmsucmVhZCIsImtleS5yZWFkIl0sImlzcyI6Imh0dHBzOi8vYXV0aC5zYW5kYm94LmxlYW50ZWNoLm1lIiwiY3VzdG9tZXJzIjpbeyJpZCI6IjE2ODFjMzRjLWE4OTUtNDFhZi05MTEwLWUyNGIyNzhmZDY1OSJ9XSwiZXhwIjoxNzU5ODExNjIwLCJpYXQiOjE3NTk4MDgwMjAsImp0aSI6ImUzZmFiYmY3LTViZGItNDE3My1hNzEwLTYxZDc3YzBlYjQzNSIsImFwcGxpY2F0aW9ucyI6W3siaWQiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIifV19.R9IpOkNIGgteMr7pG5bdg9IjdI0UDrkmXe6GiBfXvaIrnQmoLeNNd2CRnRbffmSPk-5idMXKxtrUzGjKjt1ouEWLZJi01FociYDo0iJHkz7VM4c_AxWsgq_XB1RvfX-FuLQhGhLwVaVF3bxUGOafn5yjtfwMJkH17IeVAIILOwiknhcGwhXw3C1-7H0dAZFrxR-cPPp_ROMMXRv7xcJVlMLBi1MPrQZRQmu1JxdTvEsLcs-RFCUqgb04xQr9UNDF6cHg-SwyRd77QSr4zRCl3bKHf4KaDUn0wztiynsmm6WjpBs6Np_I9mdWYbiA57_yy9vj9-2-7tujd2TCaLIE2w',
  customer_id: '1681c34c-a895-41af-9110-e24b278fd659',
  permissions: ["identity", "accounts", "transactions", "balance"],
  sandbox: true,
  callback: function(response) {
    console.log('✅ Lean Connect 回调:', response);

    if (response.status === 'SUCCESS') {
      console.log('🎉 连接成功!');
      console.log('Entity ID:', response.entity_id);

      // 显示弹窗方便复制Entity ID
      prompt('✅ 连接成功！请复制 Entity ID:', response.entity_id);

      // 也可以自动发送到你的后端（可选）
      // fetch('http://localhost:8000/api/webhook/entity-created', {
      //   method: 'POST',
      //   headers: {'Content-Type': 'application/json'},
      //   body: JSON.stringify({entity_id: response.entity_id, customer_id: '1681c34c-a895-41af-9110-e24b278fd659'})
      // });
    } else if (response.status === 'ERROR') {
      console.error('❌ 连接失败:', response);
      alert('连接失败: ' + response.error_message);
    }
  },
  exit: function(response) {
    console.log('👋 用户退出:', response);
  }
})

// ========================================
// 使用步骤:
// ========================================
// 1. 访问 https://dev.leantech.me
// 2. 按 F12 打开开发者工具
// 3. 切换到 Console 标签
// 4. 复制上面的代码并粘贴到控制台
// 5. 按回车执行
// 6. 在弹出的Lean界面选择 "Lean Mock Bank"
// 7. 登录凭证:
//    用户名: sanakemmer9923
//    密码: zLJxcoBq
// 8. 完成授权流程
// 9. 成功后会弹窗显示 Entity ID
// 10. 复制 Entity ID 用于后续测试
// ========================================

// ⚠️ 注意事项:
// - Token有效期约1小时，过期需重新生成
// - 重新生成命令:
//   python generate_lean_connect_config.py
// ========================================
