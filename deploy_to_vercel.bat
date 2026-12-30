@echo off
echo ============================================
echo Focus Mate - Vercel Deployment Script
echo ============================================
echo.

cd frontend

echo Checking if Vercel CLI is installed...
where vercel >nul 2>nul
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Vercel CLI not found!
    echo.
    echo Installing Vercel CLI...
    npm install -g vercel
    echo.
)

echo.
echo ============================================
echo Deploying to Vercel...
echo ============================================
echo.
echo After deployment, remember to:
echo 1. Add environment variables in Vercel dashboard
echo 2. Update ALLOWED_ORIGINS in Render backend
echo.

vercel --prod

echo.
echo ============================================
echo Deployment initiated!
echo ============================================
echo.
echo Next steps:
echo 1. Go to Vercel dashboard: https://vercel.com/dashboard
echo 2. Add environment variables:
echo    - VITE_API_URL=https://focusmate-backend.onrender.com/api
echo    - VITE_WS_URL=wss://focusmate-backend.onrender.com
echo 3. Redeploy to apply changes
echo.
pause
