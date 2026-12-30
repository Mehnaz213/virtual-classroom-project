# Focus Mate - Deployment Quick Start

## 🚀 TL;DR - Deploy in 30 Minutes

### Prerequisites
- [ ] Code pushed to GitHub
- [ ] Accounts: Render + Vercel
- [ ] Docker Desktop installed (for local testing)

---

## Phase 1: Local Testing (Optional but Recommended)

```cmd
# 1. Create .env file
copy .env.example .env
# Edit .env with test values

# 2. Build and run
docker-compose -f docker-compose.prod.yml up --build

# 3. Test
# Frontend: http://localhost
# Backend: http://localhost:8000/docs
# If works → proceed to cloud deployment
```

**Full guide**: `DOCKER_TESTING.md`

---

## Phase 2: Deploy Backend (Render)

### A. Create Database
1. Render → New PostgreSQL
2. Name: `focusmate-db`
3. Copy **Internal Database URL**

### B. Create Web Service
1. Render → New Web Service
2. Connect GitHub repo
3. Settings:
   - Root: `backend`
   - Dockerfile: `Dockerfile.prod`
   - Plan: **Free**

### C. Add Environment Variables
```
ENVIRONMENT=production
DATABASE_URL=<paste-internal-db-url>
APP_SECRET_KEY=<generate-with-python-command>
ALLOWED_ORIGINS=https://your-app.vercel.app
```

Generate secret:
```cmd
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

### D. Deploy & Create Admin
1. Click "Create Web Service"
2. Wait 5-10 minutes
3. When ready, open **Shell** tab
4. Run:
```python
python
from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

db = SessionLocal()
admin = User(
    email="admin@focusmate.com",
    hashed_password=get_password_hash("YOUR_PASSWORD"),
    full_name="Admin",
    role="teacher",
    is_active=True
)
db.add(admin)
db.commit()
print(f"Created: {admin.email}")
db.close()
exit()
```

5. **Copy backend URL**: `https://focus-mate-backend.onrender.com`

**Full guide**: `DEPLOY_RENDER.md`

---

## Phase 3: Deploy Frontend (Vercel)

### A. Import Project
1. Vercel → New Project
2. Import GitHub repo
3. Settings:
   - Root: `frontend`
   - Framework: Vite
   - Build: `npm run build`
   - Output: `dist`

### B. Add Environment Variable
```
VITE_API_URL=https://focus-mate-backend.onrender.com/api
```

### C. Deploy
1. Click "Deploy"
2. Wait 2-3 minutes
3. **Copy frontend URL**: `https://your-app.vercel.app`

**Full guide**: `DEPLOY_VERCEL.md`

---

## Phase 4: Update CORS

### Go back to Render
1. Backend service → Environment
2. Update `ALLOWED_ORIGINS`:
```
https://your-app.vercel.app,https://your-app-git-main-username.vercel.app
```
3. Save (auto-redeploys)

---

## Phase 5: Configure Chrome Extension

### Edit Files
**File**: `extension/background.js`
```javascript
const DEFAULT_API_BASE = 'https://focus-mate-backend.onrender.com/api';
```

**File**: `extension/manifest.json` (optional)
```json
"host_permissions": [
  "https://focus-mate-backend.onrender.com/*",
  "https://your-app.vercel.app/*"
]
```

### Reload Extension
1. Chrome: `chrome://extensions`
2. Find Focus Mate → Click **Reload**

**Full guide**: `extension/CONFIG.md`

---

## Phase 6: Test Everything

### Quick Test
1. Visit: `https://your-app.vercel.app`
2. Register teacher account
3. Create session
4. Register student account (new tab)
5. Join session
6. Enable camera → see labels
7. Switch tabs → check teacher dashboard

**Full checklist**: `TESTING_CHECKLIST.md`

---

## URLs Reference

Fill these in after deployment:

| Service | URL |
|---------|-----|
| **Frontend** | `https://__________.vercel.app` |
| **Backend API** | `https://__________.onrender.com` |
| **Backend Docs** | `https://__________.onrender.com/docs` |
| **WebSocket** | `wss://__________.onrender.com` |
| **Database** | *Internal only* (Render dashboard) |

---

## Environment Variables Quick Reference

### Backend (Render)
```env
ENVIRONMENT=production
DATABASE_URL=postgresql://...
APP_SECRET_KEY=<64-char-random>
ALLOWED_ORIGINS=https://your-app.vercel.app,...
ACCESS_TOKEN_EXPIRE_MINUTES=60
MEDIA_TMP_DIR=/tmp/frames
REPORTS_DIR=/tmp/reports
```

### Frontend (Vercel)
```env
VITE_API_URL=https://your-backend.onrender.com/api
```

### Docker Local Testing
```env
POSTGRES_DB=classroom_prod
POSTGRES_USER=focusmate
POSTGRES_PASSWORD=<your-local-password>
APP_SECRET_KEY=<your-local-secret>
ALLOWED_ORIGINS=http://localhost,http://localhost:80
VITE_API_URL=http://localhost:8000/api
VITE_WS_URL=ws://localhost:8000
```

---

## Common Issues

### "CORS policy blocked"
→ Update backend `ALLOWED_ORIGINS`, save, wait 2min for redeploy

### "Database connection failed"
→ Check `DATABASE_URL` matches Render's Internal URL

### "Backend not responding"
→ Render free tier sleeps after 15min - first request slow (normal)

### "WebSocket failed"
→ Check backend supports WSS (Render does automatically)

### "Camera not working"
→ Requires HTTPS (Vercel provides) + user permission

---

## Security Checklist

Before sharing with users:

- [ ] Generated strong `APP_SECRET_KEY` (not default)
- [ ] Admin password is secure
- [ ] `ALLOWED_ORIGINS` only includes your domains (not `*`)
- [ ] Database password is strong
- [ ] No secrets in Git repository
- [ ] HTTPS enabled (Vercel/Render do this automatically)

---

## Cost Summary

| Service | Free Tier | Upgrade Cost |
|---------|-----------|--------------|
| **Vercel** | 100GB/month | $20/month |
| **Render** | 750hrs/month | $7/service/month |
| **Total** | **$0/month** | ~$30/month if needed |

---

## File Structure Overview

```
backend/
├── Dockerfile.prod          # Production backend image
├── .env.example            # Backend environment template
└── requirements.txt

frontend/
├── Dockerfile.prod         # Production frontend image (nginx)
├── .env.example           # Frontend environment template
└── package.json

extension/
├── background.js          # Update DEFAULT_API_BASE
├── manifest.json          # Update host_permissions
└── CONFIG.md              # Configuration guide

Root:
├── .env.example                    # Docker compose template
├── docker-compose.prod.yml         # Production docker setup
├── DEPLOY_RENDER.md                # Render guide
├── DEPLOY_VERCEL.md                # Vercel guide
├── DOCKER_TESTING.md               # Local testing
├── TESTING_CHECKLIST.md            # Full test suite
└── DEPLOYMENT_QUICK_START.md       # This file!
```

---

## Support Resources

- **Render Docs**: https://render.com/docs
- **Vercel Docs**: https://vercel.com/docs
- **FastAPI Docs**: https://fastapi.tiangolo.com
- **React Docs**: https://react.dev
- **Vite Docs**: https://vitejs.dev

---

## Next Steps After Deployment

1. **Share the app**: Send Vercel URL to users
2. **Monitor usage**: Check Render/Vercel dashboards
3. **Backup database**: Export PostgreSQL data regularly
4. **Update code**: Push to GitHub → auto-deploys
5. **Add features**: Continue developing locally
6. **Scale up**: Upgrade to paid tiers if needed

---

## Deployment Timeline

| Task | Time |
|------|------|
| Local Docker testing | 15 min |
| Render backend setup | 15 min |
| Vercel frontend setup | 10 min |
| CORS configuration | 2 min |
| Extension update | 5 min |
| Testing | 20 min |
| **Total** | **~70 minutes** |

---

## Pro Tips

💡 **Tip 1**: Test locally with Docker first - catches 90% of issues  
💡 **Tip 2**: Save all URLs and credentials in a secure password manager  
💡 **Tip 3**: Render free tier sleeps - explain to users first request is slow  
💡 **Tip 4**: Use Vercel preview deployments for testing before production  
💡 **Tip 5**: Enable Render/Vercel notifications for deployment status  

---

## Troubleshooting Quick Links

- **Logs**: Render Dashboard → Logs tab
- **Environment**: Render/Vercel → Settings → Environment Variables
- **Database**: Render → PostgreSQL → Connect
- **Build Errors**: Check Render/Vercel deployment logs
- **Runtime Errors**: Check browser console (F12)

---

## Success Indicators

✅ Backend: Visit `/docs` endpoint - shows Swagger UI  
✅ Frontend: Login page loads, no console errors  
✅ Database: Can create and login users  
✅ WebSocket: Real-time updates work  
✅ Camera: Face detection works (HTTPS required)  
✅ Extension: Tab switches tracked  

**All working?** → You're live! 🎉

---

## Emergency Rollback

If production breaks:

### Vercel
1. Deployments → Previous deployment → Promote to Production

### Render
1. Manual Deploy → Redeploy previous commit
2. Or: Update environment variable back to working value

### Database
⚠️ **No rollback** - backup regularly!

---

## Maintenance

### Weekly
- Check Render/Vercel usage (stay within free tier)
- Review error logs

### Monthly
- Update dependencies (security patches)
- Backup database
- Review user feedback

### As Needed
- Scale up if traffic increases
- Add monitoring (Sentry, etc.)
- Optimize performance

---

**🚀 You're ready to deploy! Follow this guide step-by-step and you'll be live in about an hour.**

For detailed instructions, see the full deployment guides:
- `DOCKER_TESTING.md` - Test locally first
- `DEPLOY_RENDER.md` - Backend deployment
- `DEPLOY_VERCEL.md` - Frontend deployment
- `TESTING_CHECKLIST.md` - Verify everything works

**Good luck! 🎯**
