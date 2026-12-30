# Focus Mate - Vercel Deployment Guide

## Overview
This guide walks you through deploying the Focus Mate frontend (React + Vite) to Vercel's free tier.

**Timeline**: ~10 minutes  
**Cost**: $0 (Free tier)  
**Prerequisites**: Backend already deployed to Render

---

## Prerequisites

✅ Backend deployed to Render (see `DEPLOY_RENDER.md`)  
✅ Backend URL ready (e.g., `https://focus-mate-backend.onrender.com`)  
✅ GitHub account with repository  
✅ Vercel account (sign up at [vercel.com](https://vercel.com))

---

## Part 1: Prepare Frontend for Deployment

### 1.1 Verify Build Works Locally

```bash
cd frontend
npm install
npm run build
```

Should create `dist/` folder with built files.

If errors occur, fix them before deploying!

---

## Part 2: Deploy to Vercel

### Method 1: Vercel Dashboard (Recommended)

#### 2.1 Import Project

1. Login to [Vercel Dashboard](https://vercel.com/dashboard)
2. Click **"Add New..."** → **"Project"**
3. Import your GitHub repository:
   - Click **"Import Git Repository"**
   - Select: `focus-mate-classroom` (or your repo name)
   - Click **"Import"**

#### 2.2 Configure Build Settings

Vercel auto-detects Vite, but verify:

| Setting | Value |
|---------|-------|
| **Framework Preset** | `Vite` |
| **Root Directory** | `frontend` |
| **Build Command** | `npm run build` |
| **Output Directory** | `dist` |
| **Install Command** | `npm install` |

#### 2.3 Add Environment Variables

Click **"Environment Variables"** section:

| Key | Value |
|-----|-------|
| `VITE_API_URL` | `https://focus-mate-backend.onrender.com/api` |

**Don't add** `VITE_WS_URL` - it auto-detects from API URL!

Replace `focus-mate-backend.onrender.com` with your actual Render backend URL.

#### 2.4 Deploy!

1. Click **"Deploy"**
2. Wait 2-3 minutes for build
3. Watch build logs for errors
4. When complete, Vercel shows: **"Your project is ready"** 🎉

#### 2.5 Get Your Frontend URL

After deployment:
- Production URL: `https://your-app.vercel.app`
- Also get preview URLs: `https://your-app-git-main-username.vercel.app`

**Copy both URLs** - you need them for CORS configuration!

---

### Method 2: Vercel CLI (Alternative)

#### 2.1 Install Vercel CLI

```bash
npm install -g vercel
```

#### 2.2 Login

```bash
vercel login
```

Follow prompts to authenticate.

#### 2.3 Deploy

```bash
cd frontend
vercel
```

Answer prompts:
- Set up and deploy? **Y**
- Which scope? Choose your account
- Link to existing project? **N**
- Project name? `focus-mate`
- Directory? `./` (already in frontend/)
- Want to override settings? **N**

#### 2.4 Add Environment Variables

```bash
vercel env add VITE_API_URL production
```

Paste: `https://focus-mate-backend.onrender.com/api`

#### 2.5 Redeploy with Environment Variables

```bash
vercel --prod
```

---

## Part 3: Update Backend CORS

### 3.1 Add Vercel URLs to Allowed Origins

Go back to Render:

1. Render Dashboard → **focus-mate-backend** → **Environment**
2. Find `ALLOWED_ORIGINS`
3. Update to include Vercel URLs:

```
https://your-app.vercel.app,https://your-app-git-main-username.vercel.app
```

4. Click **"Save Changes"**
5. Wait ~2 minutes for backend to redeploy

---

## Part 4: Test Frontend

### 4.1 Open Your App

Visit: `https://your-app.vercel.app`

Should see Focus Mate login page!

### 4.2 Test Login

1. Click **"Register"** (or use admin account from Render)
2. Create account:
   - Email: `teacher@test.com`
   - Password: Choose strong password
   - Full Name: `Test Teacher`
   - Role: **Teacher**
3. Click **"Register"**
4. Should redirect to teacher dashboard ✅

### 4.3 Test WebSocket Connection

1. As teacher, create a new session
2. Open browser DevTools → **Console**
3. Look for: `WebSocket connection established` ✅
4. Should see real-time updates

### 4.4 Test Webcam Access

1. Join session as student
2. Allow camera permission
3. Should see face detection working
4. Labels: FOCUSED, LOOKING_LEFT, etc.

**Note**: Webcam only works over HTTPS - Vercel provides this automatically!

---

## Part 5: Configure Chrome Extension

### 5.1 Update Extension Default URL

Edit `extension/background.js`:

```javascript
const DEFAULT_API_BASE = 'https://focus-mate-backend.onrender.com/api';
```

### 5.2 Reload Extension

1. Chrome: `chrome://extensions`
2. Find **Focus Mate Extension**
3. Click **Reload** (circular arrow)

### 5.3 Test Extension

1. Login as student on Vercel app
2. Join a session
3. Configure extension (see `extension/CONFIG.md`)
4. Switch tabs → badge should increment ✅

---

## Vercel Free Tier Limits

| Resource | Limit |
|----------|-------|
| **Bandwidth** | 100 GB/month |
| **Builds** | Unlimited |
| **Build Time** | 6,000 minutes/month |
| **Serverless Functions** | 100 GB-hours |
| **Domains** | Unlimited custom domains |
| **Team Members** | 1 (Hobby plan) |

**Plenty for personal and small-scale use!**

---

## Custom Domain (Optional)

### Add Your Own Domain

1. Buy domain from Namecheap, GoDaddy, etc.
2. Vercel Dashboard → Your Project → **Settings** → **Domains**
3. Click **"Add"**
4. Enter: `focusmate.yourdomain.com`
5. Follow DNS instructions (add A/CNAME records)
6. Wait 10-30 minutes for DNS propagation
7. Vercel auto-provisions SSL certificate ✅

---

## Automatic Deployments

### Every Git Push Triggers Build

Vercel watches your GitHub repo:
- Push to `main` → Production deploy
- Push to other branches → Preview deploy
- Pull requests → Preview deploy

### Preview Deployments

Each commit gets unique URL:
- `https://your-app-git-feature-branch.vercel.app`
- Perfect for testing before merging!

---

## Monitoring & Analytics

### View Deployment Logs

1. Vercel Dashboard → Your Project
2. Click **"Deployments"** tab
3. Click any deployment → See build logs

### View Analytics (Optional)

Vercel provides:
- Page views
- Top pages
- Visitor locations
- Performance metrics

Enable in: **Settings** → **Analytics**

---

## Troubleshooting

### Build Failed

**Error**: `Module not found`  
**Fix**: 
```bash
cd frontend
npm install
npm run build
```
Fix any errors, commit, and push again.

**Error**: `Command "npm run build" exited with 1`  
**Fix**: Check build logs for TypeScript/ESLint errors

### CORS Errors in Browser

**Error**: Console shows "CORS policy blocked"  
**Fix**:
1. Verify backend `ALLOWED_ORIGINS` includes Vercel URL
2. Check URL format: `https://your-app.vercel.app` (no trailing slash)
3. Wait for backend to redeploy after CORS update

### API Calls Failing

**Error**: Network errors or 404s  
**Fix**:
1. Check `VITE_API_URL` is correct
2. Must end with `/api`
3. Backend must be awake (Render free tier sleeps)
4. Test backend: `https://your-backend.onrender.com/docs`

### WebSocket Connection Failed

**Error**: WebSocket error in console  
**Fix**:
1. Check backend supports WebSocket (Render does)
2. Verify `VITE_WS_URL` auto-converts HTTPS → WSS
3. Check firewall/network doesn't block WebSocket

### Environment Variables Not Working

**Error**: Still using `localhost`  
**Fix**:
1. Verify env vars in Vercel Dashboard → **Settings** → **Environment Variables**
2. Redeploy: **Deployments** → **...** → **Redeploy**
3. Check variable names exactly match: `VITE_API_URL` (case-sensitive)

---

## Update Deployment

### Method 1: Git Push (Automatic)

```bash
git add .
git commit -m "Updated feature"
git push origin main
```

Vercel auto-deploys in ~2 minutes!

### Method 2: Redeploy Same Version

Vercel Dashboard:
1. **Deployments** tab
2. Latest deployment → **...** → **Redeploy**

### Method 3: Rollback

1. **Deployments** tab
2. Find previous successful deployment
3. Click **...** → **Promote to Production**

---

## Production Checklist

Before sharing with users:

- [ ] Backend CORS includes Vercel URLs
- [ ] Environment variables set correctly
- [ ] WebSocket connection works
- [ ] Webcam access works (HTTPS required)
- [ ] Chrome extension configured for production
- [ ] Admin account created securely
- [ ] All features tested end-to-end
- [ ] Error tracking enabled (optional: Sentry)
- [ ] Analytics enabled (optional: Vercel Analytics)

---

## Performance Tips

### 1. Enable Caching

Already configured in `Dockerfile.prod`!
- Static assets cached for 1 year
- Gzip compression enabled

### 2. Optimize Images

If you add images later:
```bash
npm install sharp
```

### 3. Code Splitting

Vite automatically splits code by route.

### 4. Lazy Loading

Already using React.lazy for routes in `App.tsx`.

---

## Security Best Practices

✅ **HTTPS Enforced**: Vercel provides automatic SSL  
✅ **Environment Variables**: Not exposed to client  
✅ **CSP Headers**: Configure in `vercel.json` if needed  
✅ **No Secrets in Code**: All sensitive data in env vars

---

## Useful Commands

### Preview Build Locally

```bash
cd frontend
npm run build
npm run preview
```

Opens production build at `http://localhost:4173`

### Check Bundle Size

```bash
npm run build
```

Look for: `dist/assets/*.js` sizes

### Clear Cache

```bash
rm -rf node_modules dist
npm install
npm run build
```

---

## Vercel Configuration File (Optional)

Create `vercel.json` in `frontend/` for advanced config:

```json
{
  "buildCommand": "npm run build",
  "outputDirectory": "dist",
  "devCommand": "npm run dev",
  "installCommand": "npm install",
  "framework": "vite",
  "rewrites": [
    { "source": "/(.*)", "destination": "/" }
  ],
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        {
          "key": "X-Frame-Options",
          "value": "SAMEORIGIN"
        },
        {
          "key": "X-Content-Type-Options",
          "value": "nosniff"
        }
      ]
    }
  ]
}
```

---

## Next Steps

✅ Frontend deployed on Vercel!

Now:
1. ✅ **Backend CORS Updated**: Added Vercel URLs
2. ✅ **Chrome Extension Configured**: Updated URLs
3. **Test Everything**: Follow `TESTING_CHECKLIST.md`

---

## Support & Resources

- Vercel Docs: https://vercel.com/docs
- Vercel Status: https://vercel-status.com
- Vite Docs: https://vitejs.dev
- React Docs: https://react.dev

---

**🎉 Congratulations!** Your frontend is now live on Vercel!

Access your app at: `https://your-app.vercel.app`
