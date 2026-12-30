# Focus Mate - Local Docker Testing Guide

## Overview
Test your production Docker setup locally before deploying to Render/Vercel.

**Purpose**: Catch configuration issues early  
**Timeline**: ~15 minutes  
**Prerequisites**: Docker Desktop installed

---

## Why Test Locally First?

✅ Verify Dockerfiles build correctly  
✅ Test PostgreSQL connection  
✅ Catch environment variable issues  
✅ Validate health checks  
✅ Debug faster than cloud deployment

---

## Step 1: Install Docker Desktop

### Windows
1. Download: [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)
2. Install and restart computer
3. Start Docker Desktop
4. Verify: `docker --version`

### Check Docker is Running
```cmd
docker ps
```
Should show empty list (not an error).

---

## Step 2: Prepare Environment Files

### 2.1 Create Root .env File

Copy the example:
```cmd
copy .env.example .env
```

Edit `.env` and fill in:
```env
POSTGRES_DB=classroom_prod
POSTGRES_USER=focusmate
POSTGRES_PASSWORD=local_test_password_123

APP_SECRET_KEY=local_testing_secret_key_min_64_chars_abcdefghijklmnopqrstuvwxyz

ALLOWED_ORIGINS=http://localhost,http://localhost:80

VITE_API_URL=http://localhost:8000/api
VITE_WS_URL=ws://localhost:8000
```

**Important**: These are for LOCAL TESTING only - not for production!

---

## Step 3: Build Docker Images

### 3.1 Build All Services

```cmd
docker-compose -f docker-compose.prod.yml build
```

**Expected output**:
- Downloads base images (Python, Node, PostgreSQL, Nginx)
- Installs dependencies
- Takes 5-10 minutes first time
- Shows "Successfully built" for each service ✅

**If build fails**:
- Check Dockerfile.prod files exist
- Verify requirements.txt and package.json exist
- Check Docker has internet access

### 3.2 Verify Images Created

```cmd
docker images
```

Should show:
- `virtual classroom project-backend`
- `virtual classroom project-frontend`
- `postgres:15-alpine`
- `nginx:alpine`

---

## Step 4: Start Services

### 4.1 Start All Containers

```cmd
docker-compose -f docker-compose.prod.yml up
```

**Expected output**:
```
Creating focusmate_db_prod ... done
Creating focusmate_backend_prod ... done
Creating focusmate_frontend_prod ... done
Attaching to focusmate_db_prod, focusmate_backend_prod, focusmate_frontend_prod
```

Watch logs for:
- Database: `database system is ready to accept connections` ✅
- Backend: `Application startup complete` ✅
- Frontend: `nginx` starts ✅

**Leave this running** - open new terminal for testing.

---

## Step 5: Test Database

### 5.1 Check Database Container

New terminal:
```cmd
docker ps
```

Should show 3 running containers.

### 5.2 Connect to Database

```cmd
docker exec -it focusmate_db_prod psql -U focusmate -d classroom_prod
```

Inside PostgreSQL:
```sql
-- List tables
\dt

-- Should show: users, sessions, attendance_records, etc.
-- If empty, backend hasn't initialized yet - wait 30 seconds

-- Check users table
SELECT * FROM users;

-- Exit
\q
```

---

## Step 6: Test Backend API

### 6.1 Check Health

Open browser: `http://localhost:8000/docs`

Should see **FastAPI Swagger UI** ✅

### 6.2 Create Test User via API

In Swagger UI:
1. Find **POST /api/auth/register**
2. Click **"Try it out"**
3. Enter:
```json
{
  "email": "admin@local.test",
  "password": "TestPass123!",
  "full_name": "Local Admin",
  "role": "teacher"
}
```
4. Click **"Execute"**
5. Should return: `201 Created` ✅

### 6.3 Test Login

1. Find **POST /api/auth/login/json**
2. Click **"Try it out"**
3. Enter:
```json
{
  "username": "admin@local.test",
  "password": "TestPass123!"
}
```
4. Click **"Execute"**
5. Should return JWT token ✅

---

## Step 7: Test Frontend

### 7.1 Access Frontend

Open browser: `http://localhost` (or `http://localhost:80`)

Should see **Focus Mate login page** ✅

### 7.2 Test Login

1. Email: `admin@local.test`
2. Password: `TestPass123!`
3. Click **"Login"**
4. Should redirect to teacher dashboard ✅

### 7.3 Check Browser Console

Press **F12** → Console tab

Should see:
- No CORS errors ✅
- No 404 errors ✅
- API calls to `http://localhost:8000/api` succeeding ✅

---

## Step 8: Test WebSocket

### 8.1 Create Session

1. In teacher dashboard: Click **"Create Session"**
2. Fill in details
3. Click **"Create"**
4. Should show session code ✅

### 8.2 Check WebSocket in Console

Press F12 → Console

Should see:
- `WebSocket connection established` or similar ✅
- Connection to: `ws://localhost:8000/ws/...` ✅

---

## Step 9: Test Camera (Optional)

### 9.1 Join as Student

1. Open new browser tab (or incognito)
2. Register as student
3. Join session with code
4. Enable camera
5. Should show video feed and labels ✅

**Note**: Camera may not work over HTTP (not HTTPS) - this is expected. It will work in production with HTTPS.

---

## Step 10: Check Logs

### 10.1 View All Logs

In terminal with docker-compose running:
- Scroll through logs
- Look for errors (red text)
- Backend should show API requests
- No database connection errors

### 10.2 View Individual Service Logs

```cmd
# Backend logs
docker logs focusmate_backend_prod

# Frontend logs
docker logs focusmate_frontend_prod

# Database logs
docker logs focusmate_db_prod
```

---

## Step 11: Test Health Checks

### 11.1 Check Health Status

```cmd
docker ps
```

Under **STATUS** column, should show:
- `healthy` or `Up X minutes (healthy)` ✅

If shows `unhealthy`:
```cmd
docker logs focusmate_backend_prod
```
Check for errors.

---

## Step 12: Stop Services

### 12.1 Stop Containers

Press **Ctrl+C** in terminal with docker-compose running

Then:
```cmd
docker-compose -f docker-compose.prod.yml down
```

**To also remove volumes** (deletes database data):
```cmd
docker-compose -f docker-compose.prod.yml down -v
```

---

## Troubleshooting

### "Port already in use"

**Error**: `Bind for 0.0.0.0:8000 failed: port is already allocated`

**Fix**:
```cmd
# Check what's using port
netstat -ano | findstr :8000

# Stop your local dev servers
# Then try again
```

### "Database connection failed"

**Error**: Backend logs show database errors

**Fix**:
1. Check database container is running: `docker ps`
2. Verify DATABASE_URL in backend matches POSTGRES_* vars
3. Wait 30 seconds for database to initialize

### "Build failed"

**Error**: Docker build errors

**Fix**:
1. Check Dockerfile.prod exists in correct location
2. Verify requirements.txt / package.json exist
3. Check Docker has disk space: `docker system df`
4. Clean up: `docker system prune`

### "Frontend shows blank page"

**Error**: White screen, no content

**Fix**:
1. Check frontend logs: `docker logs focusmate_frontend_prod`
2. Verify build completed successfully
3. Check nginx is serving files: `docker exec focusmate_frontend_prod ls /usr/share/nginx/html`

### "CORS errors"

**Error**: Browser console shows CORS blocked

**Fix**:
1. Check ALLOWED_ORIGINS in .env includes `http://localhost`
2. Restart backend: `docker-compose -f docker-compose.prod.yml restart backend`

---

## Success Checklist

Before deploying to cloud:

- [ ] Docker builds without errors
- [ ] Database initializes and creates tables
- [ ] Backend API responds at `/docs`
- [ ] User registration works
- [ ] Login returns JWT token
- [ ] Frontend loads at `http://localhost`
- [ ] Can create and join sessions
- [ ] WebSocket connects
- [ ] No critical errors in logs
- [ ] Health checks passing

**All checked?** → Ready for cloud deployment! 🚀

---

## Useful Commands

### View running containers
```cmd
docker ps
```

### View all containers (including stopped)
```cmd
docker ps -a
```

### Stop specific container
```cmd
docker stop focusmate_backend_prod
```

### Restart specific container
```cmd
docker restart focusmate_backend_prod
```

### View container resource usage
```cmd
docker stats
```

### Remove all stopped containers
```cmd
docker container prune
```

### Remove unused images
```cmd
docker image prune
```

### Full cleanup (removes everything)
```cmd
docker system prune -a --volumes
```

**Warning**: Last command deletes all Docker data!

---

## Development vs Production Docker

### Development (current docker-compose.yml)
- Dev servers (hot reload)
- Mounts source code as volumes
- Shows detailed logs
- SQLite database (optional)

### Production (docker-compose.prod.yml)
- Production servers (nginx, uvicorn workers)
- Code baked into image
- PostgreSQL database
- Health checks enabled
- Optimized for performance

**Use production setup** to test what will actually deploy!

---

## Next Steps

✅ Local Docker testing successful?

Now:
1. Push code to GitHub
2. Deploy backend to Render: `DEPLOY_RENDER.md`
3. Deploy frontend to Vercel: `DEPLOY_VERCEL.md`
4. Run production tests: `TESTING_CHECKLIST.md`

---

## Tips

💡 **Tip 1**: Keep `.env` file local only - never commit to Git  
💡 **Tip 2**: Test after every configuration change  
💡 **Tip 3**: Read logs carefully - they tell you exactly what's wrong  
💡 **Tip 4**: Docker caches layers - use `--no-cache` flag if needed  
💡 **Tip 5**: Clean up regularly: `docker system prune`

---

**🐳 Happy Docker Testing!**
