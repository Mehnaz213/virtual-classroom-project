# Update Frontend with Backend URL
param(
    [Parameter(Mandatory=$true)]
    [string]$BackendURL
)

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  Updating Frontend Configuration" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Remove trailing slash if present
$BackendURL = $BackendURL.TrimEnd('/')

Write-Host "Backend URL: $BackendURL" -ForegroundColor Yellow
Write-Host "Frontend URL: https://focusmate-frontend-one.vercel.app" -ForegroundColor Yellow
Write-Host ""

# Update vercel.json
$vercelJsonPath = "frontend/vercel.json"
$vercelJson = Get-Content $vercelJsonPath -Raw | ConvertFrom-Json

$vercelJson.env.VITE_API_URL = "$BackendURL/api"
$vercelJson.env.VITE_WS_URL = "wss://$($BackendURL.Replace('https://',''))"
$vercelJson.build.env.VITE_API_URL = "$BackendURL/api"
$vercelJson.build.env.VITE_WS_URL = "wss://$($BackendURL.Replace('https://',''))"

$vercelJson | ConvertTo-Json -Depth 10 | Set-Content $vercelJsonPath

Write-Host "[1/3] Updated vercel.json" -ForegroundColor Green

# Update render.yaml CORS
$renderYamlPath = "render.yaml"
$renderYaml = Get-Content $renderYamlPath -Raw

$frontendURL = "https://focusmate-frontend-one.vercel.app"
$allowedOrigins = "`"[`\`"$frontendURL`\`"]`""

$renderYaml = $renderYaml -replace "value: '\[.*\]'", "value: $allowedOrigins"
$renderYaml | Set-Content $renderYamlPath

Write-Host "[2/3] Updated render.yaml CORS" -ForegroundColor Green

# Commit and push
git add frontend/vercel.json render.yaml
git commit -m "Configure production URLs: Backend $BackendURL, Frontend $frontendURL"
git push origin main

Write-Host "[3/3] Pushed to GitHub" -ForegroundColor Green

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "  Next Steps:" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Redeploy frontend with new config:" -ForegroundColor Yellow
Write-Host "   cd frontend ; vercel --prod" -ForegroundColor White
Write-Host ""
Write-Host "2. Update CORS in Render dashboard:" -ForegroundColor Yellow
Write-Host "   - Go to your backend service" -ForegroundColor White
Write-Host "   - Environment tab" -ForegroundColor White
Write-Host "   - Edit ALLOWED_ORIGINS" -ForegroundColor White
Write-Host "   - Set to: [`"$frontendURL`"]" -ForegroundColor White
Write-Host ""
