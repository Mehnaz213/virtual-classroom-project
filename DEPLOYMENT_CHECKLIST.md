# 📋 Focus Mate Deployment Checklist

Use this checklist to track your deployment progress. Check off each item as you complete it.

---

## ✅ Pre-Deployment (COMPLETED)

- [x] Docker builds successful locally
- [x] All TypeScript errors fixed
- [x] Production secrets generated
- [x] Code committed to Git
- [x] Code pushed to GitHub
- [x] `.gitignore` configured correctly
- [x] All deployment documentation created

**GitHub Repository:** https://github.com/Mehnaz213/virtual-classroom-project

---

## 🔐 Secrets to Save

Copy these to a secure password manager:

```
APP_SECRET_KEY=R1VdFDxkud4z93uvOCJA12vgUIIBM-6FVJdsq786P75N1c2zpOjNqi_GPy28sDovobm3_X1KAeZ0MgVWMMRBVA

POSTGRES_PASSWORD=qccZfixUWZZjE3bfkMKj4cT9VZPJnxqX

Admin Password: n%&2q*SzWxFt6XWs4RUI
```

- [ ] **Saved in password manager**

---

## 🗄️ Part 1: Render Account Setup

- [ ] Created Render account at https://render.com
- [ ] Connected GitHub account to Render
- [ ] Verified email address

---

## 💾 Part 2: PostgreSQL Database on Render

- [ ] Created new PostgreSQL database
  - Name: `focusmate-db`
  - Database: `classroom_prod`
  - User: `focusmate`
  - Plan: Free
- [ ] Database is "Available" (green status)
- [ ] **Copied Internal Database URL**
  - Format: `postgres://focusmate:XXXXX@dpg-XXXXX-a/classroom_prod`
  - Saved to: _______________

---

## 🖥️ Part 3: Backend Web Service on Render

### Create Service
- [ ] Created new Web Service
- [ ] Connected to GitHub repo: `Mehnaz213/virtual-classroom-project`
- [ ] Configured:
  - Name: `focusmate-backend`
  - Branch: `main`
  - Root Directory: `backend`
  - Runtime: `Docker`
  - Plan: Free

### Environment Variables
Added all required variables:

- [ ] `ENVIRONMENT=production`
- [ ] `DATABASE_URL=<Internal DB URL from Part 2>`
- [ ] `APP_SECRET_KEY=R1VdFDxkud4z93uvOCJA12vgUIIBM-6FVJdsq786P75N1c2zpOjNqi_GPy28sDovobm3_X1KAeZ0MgVWMMRBVA`
- [ ] `ALLOWED_ORIGINS=["https://focusmate-frontend.vercel.app"]`
- [ ] `ACCESS_TOKEN_EXPIRE_MINUTES=60`
- [ ] `MEDIA_TMP_DIR=/tmp/frames`
- [ ] `REPORTS_DIR=/tmp/reports`

### Deploy and Test
- [ ] Clicked "Create Web Service"
- [ ] Build completed successfully (check logs)
- [ ] Service status is "Live" (green)
- [ ] **Backend URL:** https://focusmate-backend.onrender.com
- [ ] Tested: Visited `/docs` endpoint and saw Swagger UI

---

## 🌐 Part 4: Frontend on Vercel

### Install Vercel CLI
- [ ] Opened PowerShell/Terminal
- [ ] Ran: `npm install -g vercel`
- [ ] Ran: `vercel login`
- [ ] Authenticated successfully

### Deploy Frontend
- [ ] Navigated to frontend folder: `cd frontend`
- [ ] Ran: `vercel --prod`
- [ ] Answered setup questions:
  - Project name: `focusmate-frontend`
  - Build command: `npm run build`
  - Output directory: `dist`
- [ ] Deployment completed successfully
- [ ] **Frontend URL:** https://focusmate-frontend.vercel.app

### Environment Variables in Vercel
- [ ] Opened Vercel dashboard
- [ ] Selected project: `focusmate-frontend`
- [ ] Went to Settings → Environment Variables
- [ ] Added: `VITE_API_URL=https://focusmate-backend.onrender.com/api`
- [ ] Added: `VITE_WS_URL=wss://focusmate-backend.onrender.com`
- [ ] Clicked "Redeploy" to apply changes
- [ ] Redeployment completed

---

## 🔄 Part 5: Update CORS Settings

- [ ] Opened Render dashboard
- [ ] Selected backend service: `focusmate-backend`
- [ ] Went to Environment tab
- [ ] Updated `ALLOWED_ORIGINS` to include Vercel URLs:
  ```
  ["https://focusmate-frontend.vercel.app","https://focusmate-frontend-git-main-mehnaz213.vercel.app"]
  ```
- [ ] Saved changes
- [ ] Backend redeployed automatically
- [ ] Backend is "Live" again

---

## 🧪 Part 6: End-to-End Testing

### Backend Testing
- [ ] Visited: https://focusmate-backend.onrender.com/docs
- [ ] Swagger UI loaded successfully
- [ ] Tested `/api/auth/register` endpoint
- [ ] Received 200 OK response

### Frontend Testing
- [ ] Visited: https://focusmate-frontend.vercel.app
- [ ] Login page loaded
- [ ] No console errors in browser DevTools
- [ ] CSS styles loaded correctly

### Full User Flow
- [ ] Registered teacher account
  - Email: _______________
  - Password: _______________
- [ ] Logged in as teacher
- [ ] Created classroom session
- [ ] Copied join code: _______________
- [ ] Opened incognito/different browser
- [ ] Registered student account
  - Email: _______________
  - Password: _______________
- [ ] Joined classroom with code
- [ ] Tested video feed (camera permissions)
- [ ] Verified attention tracking working
- [ ] Teacher saw student in dashboard
- [ ] Ended session
- [ ] Generated report successfully
- [ ] Downloaded/viewed report PDF

---

## 🔧 Part 7: Chrome Extension (Optional)

- [ ] Opened `extension/background.js`
- [ ] Updated `API_BASE_URL` to: `https://focusmate-backend.onrender.com/api`
- [ ] Updated `WS_BASE_URL` to: `wss://focusmate-backend.onrender.com`
- [ ] Saved file
- [ ] Opened Chrome: `chrome://extensions/`
- [ ] Enabled "Developer mode"
- [ ] Clicked "Load unpacked"
- [ ] Selected `extension` folder
- [ ] Extension loaded successfully
- [ ] Tested extension functionality

---

## 📊 Part 8: Monitoring Setup

### Render Monitoring
- [ ] Bookmarked Render dashboard
- [ ] Set up email notifications (Settings → Notifications)
- [ ] Checked "Deploy Started"
- [ ] Checked "Deploy Failed"
- [ ] Checked "Service Down"

### Vercel Monitoring
- [ ] Bookmarked Vercel dashboard
- [ ] Enabled Vercel Analytics (free)
- [ ] Reviewed deployment logs
- [ ] Set up GitHub integration notifications

---

## 🎯 Deployment Complete!

### Your Production URLs

**Frontend:** https://focusmate-frontend.vercel.app  
**Backend API:** https://focusmate-backend.onrender.com  
**API Docs:** https://focusmate-backend.onrender.com/docs  
**GitHub:** https://github.com/Mehnaz213/virtual-classroom-project

### Deployment Info

| Component | Platform | Status | Plan |
|-----------|----------|--------|------|
| Frontend | Vercel | ⬜ | Free |
| Backend | Render | ⬜ | Free |
| Database | Render PostgreSQL | ⬜ | Free |

---

## 🚨 Known Issues & Limitations

### Cold Starts (Render Free Tier)
- [ ] Aware that backend spins down after 15 minutes
- [ ] First request after inactivity takes 30-60 seconds
- [ ] Considered: Keep-alive ping service (optional)

### Database Expiration (Render Free)
- [ ] Aware that free PostgreSQL expires after 90 days
- [ ] Set calendar reminder for: **March 30, 2027**
- [ ] Plan: Upgrade or migrate before expiration

### File Storage
- [ ] Aware that uploaded files are ephemeral (lost on restart)
- [ ] For production use, consider: AWS S3, Cloudinary, etc.

---

## 📝 Post-Deployment Tasks

### Documentation
- [ ] Shared production URLs with team/stakeholders
- [ ] Updated README.md with deployment info
- [ ] Created user guide for teachers/students

### Maintenance
- [ ] Scheduled weekly check: Every _______________
- [ ] Monitor Render logs for errors
- [ ] Check Vercel analytics for traffic
- [ ] Review database storage usage

### Future Enhancements
- [ ] Add rate limiting to API
- [ ] Implement file upload to cloud storage
- [ ] Set up automated backups
- [ ] Add custom domain (optional)
- [ ] Upgrade to paid tier if needed

---

## 🆘 Troubleshooting

If something went wrong, check:

### Backend Issues
- [ ] Render build logs: https://dashboard.render.com
- [ ] Environment variables are correct
- [ ] Database URL format is correct
- [ ] All dependencies in requirements.txt

### Frontend Issues
- [ ] Vercel build logs: https://vercel.com/dashboard
- [ ] Environment variables set correctly
- [ ] Browser console for errors
- [ ] CORS settings in backend

### Connection Issues
- [ ] ALLOWED_ORIGINS includes Vercel URL
- [ ] VITE_API_URL is correct
- [ ] No mixed content (HTTP/HTTPS) errors

### Database Issues
- [ ] Database status is "Available"
- [ ] Connection string format: `postgresql+psycopg2://...`
- [ ] Database hasn't reached free tier limits

---

## ✅ Final Verification

- [ ] All backend endpoints working
- [ ] All frontend pages loading
- [ ] User registration working
- [ ] User login working
- [ ] Classroom creation working
- [ ] Student joining working
- [ ] Video feed working
- [ ] Attention tracking working
- [ ] Report generation working
- [ ] WebSocket connection stable
- [ ] No console errors
- [ ] No server errors in logs

---

**Deployment Date:** _______________  
**Completed By:** _______________  
**Production Ready:** ⬜ Yes / ⬜ No

---

**🎉 Congratulations! Your Focus Mate app is now live!**

Share it with the world: https://focusmate-frontend.vercel.app
