# 测试新的OAuth凭证 (PowerShell版本)

Write-Host "🔐 测试OAuth Token获取..." -ForegroundColor Green
Write-Host ""

$clientId = "87f2555b-4e25-4afd-9400-2f8398698af7"
$clientSecret = "38323665303733332d373138622d3437"

# 方案1: 使用 'api' scope (标准)
Write-Host "📍 方案1: 使用 'api' scope" -ForegroundColor Cyan
$body1 = @{
    client_id = $clientId
    client_secret = $clientSecret
    grant_type = "client_credentials"
    scope = "api"
}

try {
    $response1 = Invoke-RestMethod -Uri "https://auth.sandbox.leantech.me/oauth2/token" `
        -Method Post `
        -ContentType "application/x-www-form-urlencoded" `
        -Body $body1
    
    Write-Host "✅ 成功获取Token!" -ForegroundColor Green
    Write-Host "Access Token: $($response1.access_token.Substring(0, 50))..." -ForegroundColor Yellow
    Write-Host "Token Type: $($response1.token_type)" -ForegroundColor Yellow
    Write-Host "Expires In: $($response1.expires_in) seconds" -ForegroundColor Yellow
} catch {
    Write-Host "❌ 失败: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host $_.Exception.Response
}

Write-Host ""
Write-Host "---" -ForegroundColor Gray
Write-Host ""

# 方案2: 使用 customer 相关 scope
Write-Host "📍 方案2: 使用 customer.read customer.write scope" -ForegroundColor Cyan
$body2 = @{
    client_id = $clientId
    client_secret = $clientSecret
    grant_type = "client_credentials"
    scope = "customer.read customer.write"
}

try {
    $response2 = Invoke-RestMethod -Uri "https://auth.sandbox.leantech.me/oauth2/token" `
        -Method Post `
        -ContentType "application/x-www-form-urlencoded" `
        -Body $body2
    
    Write-Host "✅ 成功获取Token!" -ForegroundColor Green
    Write-Host "Access Token: $($response2.access_token.Substring(0, 50))..." -ForegroundColor Yellow
    Write-Host "Scope: $($response2.scope)" -ForegroundColor Yellow
} catch {
    Write-Host "❌ 失败: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""
Write-Host "✅ 测试完成" -ForegroundColor Green

