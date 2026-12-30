@echo off
echo ============================================
echo Focus Mate - Docker Production Rebuild
echo ============================================
echo.
echo This will rebuild all Docker containers...
echo.

docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml up -d

echo.
echo ============================================
echo Build complete! Checking container status...
echo ============================================
timeout /t 5 /nobreak > nul
docker-compose -f docker-compose.prod.yml ps

echo.
echo ============================================
echo View logs with:
echo   docker-compose -f docker-compose.prod.yml logs -f
echo ============================================
