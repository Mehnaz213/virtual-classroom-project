# Focus Mate - Render Deployment Guide

## Overview
This guide walks you through deploying the Focus Mate backend (FastAPI + PostgreSQL) to Render's free tier.

**Timeline**: ~15-20 minutes  
**Cost**: $0 (Free tier)

---

## Prerequisites

✅ GitHub account  
✅ Render account (sign up at [render.com](https://render.com))  
✅ Your code pushed to a GitHub repository

---

## Part 1: Push Code to GitHub

### 1.1 Initialize Git (if not already done)

```bash
cd "c:\Users\DELL\Desktop\virtual classroom project"
git init
git add .
git commit -m "Initial commit - Focus Mate project"
```

### 1.2 Create GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. Name: `focus-mate-classroom` (or your choice)
3. **Keep it Private** (recommended for now)
4. **Don't** initialize with README (you already have one)
5. Click "Create repository"

### 1.3 Push to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/focus-mate-classroom.git
git branch -M main
git push -u origin main
```

---

## Part 2: Deploy Backend to Render

### 2.1 Create PostgreSQL Database

1. Login to [Render Dashboard](https://dashboard.render.com)
2. Click **"New +"** → **"PostgreSQL"**
3. Fill in:
   - **Name**: `focusmate-db`
   - **Database**: `classroom_prod`
   - **User**: `focusmate` (auto-generated)
   - **Region**: Choose closest to you
   - **Plan**: **Free** (256 MB, expires in 90 days - can extend)
4. Click **"Create Database"**
5. **Wait 2-3 minutes** for database to provision
6. **Copy the "Internal Database URL"** - you'll need this!
   - Format: `postgresql://focusmate:...@dpg-xxx.oregon-postgres.render.com/classroom_prod`

### 2.2 Create Web Service (Backend)

1. Click **"New +"** → **"Web Service"**
2. Connect your GitHub repository:
   - Click **"Connect account"** if first time
   - Select your repository: `focus-mate-classroom`
   - Click **"Connect"**
3. Fill in settings:

| Setting | Value |
|---------|-------|
| **Name** | `focus-mate-backend` |
| **Region** | Same as database |
| **Branch** | `main` |
| **Root Directory** | `backend` |
| **Runtime** | `Docker` |
| **Dockerfile Path** | `backend/Dockerfile.prod` |
| **Plan** | **Free** (512 MB RAM, sleeps after 15min) |

4. Click **"Advanced"** to add environment variables

### 2.3 Add Environment Variables

Click **"Add Environment Variable"** for each:

| Key | Value |
|-----|-------|
| `ENVIRONMENT` | `production` |
| `DATABASE_URL` | *Paste Internal Database URL from step 2.1* |
| `APP_SECRET_KEY` | *Generate below* |
| `ALLOWED_ORIGINS` | `https://your-app.vercel.app` (update later) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `60` |
| `MEDIA_TMP_DIR` | `/tmp/frames` |
| `REPORTS_DIR` | `/tmp/reports` |

**Generate APP_SECRET_KEY**:
```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```
Copy the output and paste as `APP_SECRET_KEY`.

### 2.4 Deploy!

1. Click **"Create Web Service"**
2. **Wait 5-10 minutes** for initial deployment
3. Watch the logs for any errors
4. When you see: `Application startup complete` → Success! 🎉

### 2.5 Get Your Backend URL

After deployment completes:
- Your backend URL: `https://focus-mate-backend.onrender.com`
- Test it: `https://focus-mate-backend.onrender.com/docs` (should show API docs)

**Copy this URL** - you need it for Vercel frontend deployment!

---

## Part 3: Initialize Database

### 3.1 Verify Database Connection

1. In Render dashboard, go to your **focus-mate-backend** service
2. Click **"Shell"** tab (or **"Connect"** → **"SSH"**)
3. Run test query:

```bash
python -c "from app.db.session import engine; print('DB Connected!' if engine.connect() else 'Failed')"
```

Should output: `DB Connected!`

### 3.2 Check Tables Created

The backend automatically creates tables on startup (via `lifespan` in `app/main.py`).

Verify in Shell:
```bash
python -c "from app.db.base_class import Base; from app.db.session import engine; print([t.name for t in Base.metadata.sorted_tables])"
```

Should show: `['users', 'sessions', 'attendance_records', 'frame_events', 'tab_switch_events']`

---

## Part 4: Create Admin Account

**Important**: Fresh database, no demo accounts!

### 4.1 Use Render Shell

In your backend service Shell tab:

```bash
python
```

Then:
```python
from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

db = SessionLocal()

# Create admin teacher account
admin = User(
    email="admin@focusmate.com",
    hashed_password=get_password_hash("YOUR_SECURE_PASSWORD"),
    full_name="Admin Teacher",
    role="teacher",
    is_active=True
)
db.add(admin)
db.commit()
print(f"Admin created: {admin.email}")

# Create a test student (optional)
student = User(
    email="student@test.com",
    hashed_password=get_password_hash("test_password"),
    full_name="Test Student",
    role="student",
    is_active=True
)
db.add(student)
db.commit()
print(f"Student created: {student.email}")

db.close()
exit()
```

**Save your credentials securely!**

---

## Part 5: Test Backend API

### 5.1 Test Login

Visit: `https://focus-mate-backend.onrender.com/docs`

1. Click on **POST /api/auth/login/json**
2. Click **"Try it out"**
3. Enter:
```json
{
  "username": "admin@focusmate.com",
  "password": "YOUR_SECURE_PASSWORD"
}
```
4. Click **"Execute"**
5. Should return: `{ "access_token": "...", "token_type": "bearer" }`

✅ If you see the token → Backend is working!

### 5.2 Test Other Endpoints

Try these:
- GET `/api/auth/me` (requires auth token)
- POST `/api/class/create` (requires teacher token)
- GET `/api/class/mine` (get teacher's sessions)

---

## Part 6: Configure CORS for Frontend

After deploying frontend to Vercel (see DEPLOY_VERCEL.md):

1. Go to Render → **focus-mate-backend** → **Environment**
2. Find `ALLOWED_ORIGINS`
3. Update to include both Vercel URLs:
```
https://your-app.vercel.app,https://your-app-git-main-username.vercel.app
```
4. Click **"Save Changes"**
5. Service will auto-redeploy (~2 minutes)

---

## Render Free Tier Limits

| Resource | Limit |
|----------|-------|
| **Web Service** | 750 hours/month (always enough for 1 service) |
| **RAM** | 512 MB |
| **Sleep** | After 15 min inactivity (first request slow) |
| **Database** | 256 MB storage, 90-day expiry (can extend) |
| **Bandwidth** | 100 GB/month |

**Tip**: Free tier sleeps → first request after inactivity takes 30-60s to wake up. Consider Railway for no-sleep option.

---

## Monitoring & Logs

### View Logs
1. Render Dashboard → **focus-mate-backend**
2. Click **"Logs"** tab
3. See real-time application logs

### View Metrics
- CPU usage
- Memory usage
- Response times
- Request counts

### Check Health
Render automatically monitors the health check endpoint.

---

## Troubleshooting

### Build Failed
**Error**: `Dockerfile not found`  
**Fix**: Verify **Dockerfile Path** is set to `Dockerfile.prod` (not `Dockerfile`)

**Error**: `Module not found`  
**Fix**: Check `requirements.txt` includes all dependencies

### Database Connection Failed
**Error**: `Connection refused`  
**Fix**: 
1. Use **Internal Database URL** (not External)
2. Check database is "Available" status
3. Verify DATABASE_URL has no typos

### CORS Errors
**Error**: Browser console shows CORS errors  
**Fix**: 
1. Add Vercel URL to `ALLOWED_ORIGINS`
2. Format: `https://your-app.vercel.app` (no trailing slash)
3. Save and wait for redeploy

### Service Won't Start
**Error**: Health check failing  
**Fix**:
1. Check logs for Python errors
2. Verify DATABASE_URL is correct
3. Check all required env vars are set

---

## Next Steps

✅ Backend deployed on Render!

Now:
1. **Deploy Frontend**: Follow `DEPLOY_VERCEL.md`
2. **Update Chrome Extension**: Follow `extension/CONFIG.md`
3. **Test End-to-End**: Use testing checklist in `TESTING_CHECKLIST.md`

---

## Useful Commands

### Restart Service
Render Dashboard → Service → **"Manual Deploy"** → **"Clear build cache & deploy"**

### View Environment
```bash
env | grep -E 'DATABASE_URL|APP_SECRET|ENVIRONMENT'
```

### Check Database
```bash
python -c "from sqlalchemy import inspect; from app.db.session import engine; print(inspect(engine).get_table_names())"
```

### Generate New Secret Key
```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

---

## Security Checklist

Before going live:

- [ ] Changed `APP_SECRET_KEY` from default
- [ ] Database password is strong
- [ ] `ALLOWED_ORIGINS` only includes your domains
- [ ] Admin password is strong and saved securely
- [ ] SSL/HTTPS enabled (Render does this automatically)
- [ ] API docs endpoint `/docs` reviewed (consider disabling in production)

---

## Support & Resources

- Render Docs: https://render.com/docs
- Render Status: https://status.render.com
- FastAPI Docs: https://fastapi.tiangolo.com
- PostgreSQL Docs: https://www.postgresql.org/docs/

---

**🎉 Congratulations!** Your backend is now live on Render!
