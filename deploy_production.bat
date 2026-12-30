@echo off
echo ============================================
echo Focus Mate - Production Deployment Script
echo ============================================
echo.

cd "%~dp0"

echo [1/6] Checking prerequisites...
where vercel >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: Vercel CLI not installed!
    echo Installing now...
    npm install -g vercel
)

echo.
echo [2/6] Testing frontend build...
cd frontend
call npm run build
if %errorlevel% neq 0 (
    echo ERROR: Frontend build failed!
    pause
    exit /b 1
)
cd ..

echo.
echo [3/6] Committing deployment configurations...
git add render.yaml frontend/vercel.json
git commit -m "Add production deployment configurations"
git push origin main

echo.
echo [4/6] Deploying to Vercel...
echo.
echo Please follow the Vercel authentication prompts...
cd frontend
vercel --prod
cd ..

echo.
echo [5/6] Deployment URLs:
echo.
echo Backend will be: https://focusmate-backend.onrender.com
echo Frontend deployed to Vercel (check output above)
echo.

echo [6/6] Next steps:
echo 1. Go to https://dashboard.render.com
echo 2. Click "New +" -^> "Blueprint"
echo 3. Connect your GitHub repo: Mehnaz213/virtual-classroom-project
echo 4. Select render.yaml
echo 5. Click "Apply"
echo.
echo After backend deploys, update CORS:
echo - Add your Vercel URL to ALLOWED_ORIGINS in Render dashboard
echo.

pause
