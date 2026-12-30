@echo off
REM Test Docker Build Script
REM Tests backend and frontend Dockerfiles can build successfully

echo ========================================
echo Focus Mate - Docker Build Test
echo ========================================
echo.

echo [1/3] Testing Backend Dockerfile.prod...
echo.
docker build -f backend\Dockerfile.prod -t focusmate-backend-test backend
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Backend Docker build failed!
    exit /b 1
)
echo [SUCCESS] Backend Docker build passed!
echo.

echo [2/3] Testing Frontend Dockerfile.prod...
echo.
docker build -f frontend\Dockerfile.prod --build-arg VITE_API_URL=http://localhost:8000/api -t focusmate-frontend-test frontend
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Frontend Docker build failed!
    exit /b 1
)
echo [SUCCESS] Frontend Docker build passed!
echo.

echo [3/3] Cleaning up test images...
docker rmi focusmate-backend-test focusmate-frontend-test
echo.

echo ========================================
echo All Docker builds passed!
echo ========================================
echo.
echo Next step: Create .env file and test with docker-compose
echo   1. Copy .env.example to .env
echo   2. Fill in environment variables
echo   3. Run: docker-compose -f docker-compose.prod.yml up --build
