// ========================================
// ✅ 正确的 Lean.connect() 配置
// ========================================
// 基于Portal文档的正确调用方式

// 步骤1: 获取API Token (已完成)
// 步骤2: 创建Customer (已完成) - Customer ID: 32f85e96-be5d-452e-af37-787907562d45
// 步骤3: 获取Customer Access Token (需要重新生成，下面是示例)

// 步骤4: 正确的SDK调用
Lean.connect({
  app_token: '826e0733-718b-473a-a563-fa5b7965604b',  // ✅ App ID (不是JWT!)
  access_token: 'eyJraWQiOiJlMjY0N2NiYS0xZGVjLTRlMDAtODhlYS03MTk2NDQ4MGNkNjYiLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIiLCJhdWQiOiJodHRwczovL2xpbmsuc2FuZGJveC5sZWFudGVjaC5tZSIsIm5iZiI6MTc1OTgxMTM4MCwic2NvcGUiOlsiY3VzdG9tZXIucmVhZCIsImJlbmVmaWNpYXJ5LndyaXRlIiwicGF5bWVudC53cml0ZSIsInBheW1lbnQucmVhZCIsImRlc3RpbmF0aW9uLnJlYWQiLCJjb25uZWN0LndyaXRlIiwiY29ubmVjdC5yZWFkIiwiYXBwbGljYXRpb24ucmVhZCIsImJhbmsucmVhZCIsImtleS5yZWFkIl0sImlzcyI6Imh0dHBzOi8vYXV0aC5zYW5kYm94LmxlYW50ZWNoLm1lIiwiY3VzdG9tZXJzIjpbeyJpZCI6IjMyZjg1ZTk2LWJlNWQtNDUyZS1hZjM3LTc4NzkwNzU2MmQ0NSJ9XSwiZXhwIjoxNzU5ODE0OTgwLCJpYXQiOjE3NTk4MTEzODAsImp0aSI6ImY0ZWE2NzEwLTRkZjMtNGZjNi1hYWM5LTFlNzRmMmI5MGVmNSIsImFwcGxpY2F0aW9ucyI6W3siaWQiOiI4MjZlMDczMy03MThiLTQ3M2EtYTU2My1mYTViNzk2NTYwNGIifV19.qcFzuPk3aHfZFN7O4SJjI0rKLw3_nSeJstCMSrc5btgod3jAdKDtUrSu9bUoYYmUEg4OE4I5W2B4JQqCSjQzS12XSWrAaitp54iO-cBU-5GIuM0olfRaS1X2YCDFUimxho5I8t0UQRkk3dpkZ07qhZ2AXIMunJipJWV9eMI5Apo7e2Cq-syqdb8lPu4mnnoPbVsJ59qSpcMM55ErWMyQeswdHCdMz2jYTQip4VAtWwEmcXeEVVgOiDAv0zIi0AfSe7-DJP8fJ72zjHjul3l-PeZA4yfmFlS7M5PeZOXhOt3C9v1eLvNglLpPSMwxzM5jEO5cJfDaJ-b-Q2ZxzeCvwQ',  // ✅ Customer-scoped JWT
  customer_id: '32f85e96-be5d-452e-af37-787907562d45',
  permissions: ["identity","accounts","transactions","balance"],
  sandbox: true,
  callback: function(response) {
    console.log('✅ 回调:', response);
    if (response.status === 'SUCCESS') {
      console.log('🎉 Entity ID:', response.entity_id);
      alert('成功! Entity ID: ' + response.entity_id);
    }
  },
  exit: function(response) {
    console.log('退出:', response);
  }
})

// ========================================
// 🔑 关键发现:
// ========================================
// app_token: App ID (826e0733-...)
// access_token: Customer-scoped JWT token
//
// 需要**同时**提供两个token！
// ========================================

// 登录Mock Bank:
// Username: sanakemmer9923
// Password: zLJxcoBq
