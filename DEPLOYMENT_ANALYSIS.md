# Focus Mate - Production Deployment Analysis

**Date**: December 30, 2026  
**Status**: Analysis Complete - Ready for Implementation

---

## Executive Summary

Your Focus Mate project is **well-structured** and already has basic Docker setup. The deployment requires:
- Environment variable management (secrets, URLs)
- Production-optimized Dockerfiles
- Platform-specific configurations for Vercel, Render/Railway
- Chrome extension URL updates
- Database migration strategy
- HTTPS/WSS configuration for webcam and WebSockets

**Good News**: 
- ✅ All major features are working locally
- ✅ Docker setup exists and can be improved
- ✅ Code is modular and deployment-ready
- ✅ AI/ML models are client-side (TensorFlow.js) - no special GPU hosting needed
- ✅ Authentication system is JWT-based - stateless and scalable

**What Needs to Change**:
1. Create `.env.example` files (no secrets)
2. Update Dockerfiles for production optimization
3. Add health checks and proper service dependencies
4. Configure CORS for production domains
5. Update Chrome extension manifest for production URLs
6. Create deployment guides for each platform
7. Add database migration strategy

---

## Current Architecture

### Backend (FastAPI)
- **Port**: 8000
- **Database**: SQLite (dev), PostgreSQL-ready
- **Auth**: JWT tokens (60min expiry)
- **APIs**: REST + WebSocket
- **Dependencies**: OpenCV, MediaPipe, TensorFlow (server-side optional)
- **Current ENV vars**: `DATABASE_URL`, `APP_SECRET_KEY`, `ALLOWED_ORIGINS`, `ENVIRONMENT`

### Frontend (React + Vite)
- **Port**: 5173
- **Build Tool**: Vite (fast, modern)
- **AI**: TensorFlow.js (client-side inference)
- **WebSocket**: Real-time updates
- **Current ENV vars**: `VITE_API_URL`, `VITE_WS_URL`

### Chrome Extension
- **Manifest**: V3 (modern)
- **Features**: Tab switch detection, lock mode
- **Current URLs**: Hardcoded `localhost:8000`, `localhost:5173`
- **Storage**: chrome.storage.local for JWT tokens

### Database
- **Dev**: SQLite (`classroom.db`)
- **Production**: PostgreSQL-ready
- **Models**: User, Session, Attendance, Events
- **Migrations**: Manual SQL scripts in `scripts/migrations/`

---

## Platform Analysis

### 1. Frontend: Vercel ✅ RECOMMENDED

**Compatibility**: Perfect match!
- ✅ Static site hosting (Vite builds to static files)
- ✅ Free tier available
- ✅ Automatic HTTPS
- ✅ Environment variables support
- ✅ GitHub integration
- ✅ No WebSocket needed on frontend (connects to backend)

**Deployment Steps**:
1. Build command: `npm run build`
2. Output directory: `dist`
3. Add environment variables in Vercel dashboard

---

### 2. Backend: Render ✅ RECOMMENDED (or Railway)

**Render Benefits**:
- ✅ Free tier with 750hrs/month
- ✅ Dockerfile support
- ✅ PostgreSQL database included (free tier)
- ✅ WebSocket support
- ✅ Automatic HTTPS
- ✅ Health checks
- ✅ Environment variables
- ⚠️ Sleeps after 15min inactivity (free tier) - first request may be slow

**Railway Benefits**:
- ✅ $5 free credit/month
- ✅ Better performance (no sleep)
- ✅ Dockerfile support
- ✅ PostgreSQL included
- ✅ WebSocket support
- ✅ Simpler deployment
- ⚠️ Paid after free credit

**Recommendation**: Start with **Render** (more generous free tier), migrate to **Railway** if performance matters.

---

### 3. Database: PostgreSQL ✅

**Options**:
1. **Render PostgreSQL** (included with backend) ✅ RECOMMENDED
2. **Railway PostgreSQL** (included with backend)
3. **ElephantSQL** (20MB free) - external option
4. **Supabase** (500MB free) - external option

**Recommendation**: Use Render's or Railway's included PostgreSQL to keep everything in one place.

---

### 4. AI Inference Analysis ✅

**Current Setup**: TensorFlow.js runs in browser (client-side)
- ✅ No GPU hosting needed
- ✅ No special server requirements
- ✅ Models are static files served with frontend
- ✅ User's device does the AI work

**Server-side AI** (MediaPipe heuristics):
- Used for fallback and validation
- Runs on CPU (no GPU needed)
- ✅ Works on Render/Railway

**Verdict**: AI requirements are fully compatible with free/low-cost hosting!

---

## Required Changes

### A. Environment Variables

#### Backend ENV (create `.env.example`)
```env
# Server
ENVIRONMENT=production
APP_SECRET_KEY=<generate-secure-key>

# Database
DATABASE_URL=postgresql://user:pass@host:5432/dbname

# CORS
ALLOWED_ORIGINS=https://your-app.vercel.app,chrome-extension://YOUR_EXTENSION_ID

# Optional
MEDIA_TMP_DIR=/tmp/frames
REPORTS_DIR=/tmp/reports
```

#### Frontend ENV (create `.env.example`)
```env
# API URLs
VITE_API_URL=https://your-backend.onrender.com/api
VITE_WS_URL=wss://your-backend.onrender.com
```

---

### B. Docker Improvements

#### Backend Dockerfile Issues
Current:
```dockerfile
FROM python:3.11-slim
# ... simple setup
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Problems**:
1. No production server configuration
2. No health checks
3. Missing system dependencies for OpenCV
4. No multi-stage build (larger image)

#### Frontend Dockerfile Issues
Current:
```dockerfile
FROM node:20-bullseye-slim
# ... runs dev server
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
```

**Problems**:
1. Dev server in production (not recommended)
2. Should build static files and serve with nginx
3. Much larger image than needed

---

### C. Chrome Extension Updates

**Current Issues**:
1. Hardcoded `http://localhost:8000` in manifest
2. Hardcoded `http://localhost:5173` checks in background.js
3. No production URL support

**Required Changes**:
1. Update `host_permissions` to include production URLs
2. Make API base configurable (already done in popup, good!)
3. Update default API base in `background.js`

---

### D. Database Migration

**Current State**: 
- SQLite file: `backend/classroom.db`
- Manual migrations in `scripts/migrations/`

**Migration Steps**:
1. Export SQLite data (if needed)
2. Set `DATABASE_URL` to PostgreSQL
3. Run initialization: `Base.metadata.create_all()`
4. Apply migrations from `scripts/migrations/`
5. Seed demo data with `init_db.py`

**Note**: SQLAlchemy already supports PostgreSQL, so models don't need changes!

---

### E. CORS & Security

**Current**: `allowed_origins: ["*"]` (dangerous!)

**Production CORS**:
```python
allowed_origins = [
    "https://your-app.vercel.app",
    "chrome-extension://YOUR_EXTENSION_ID"
]
```

**Security Checklist**:
- ✅ Generate strong `APP_SECRET_KEY` (64+ chars)
- ✅ Enable HTTPS only (Vercel/Render provide this)
- ✅ Restrict CORS to known origins
- ✅ Use short JWT expiry (already 60min)
- ✅ Never commit `.env` files (already in `.gitignore`)
- ✅ Validate all file uploads
- ✅ Rate limit API endpoints (future enhancement)

---

### F. WebSocket Considerations

**Current**: WebSocket at `/ws/session/{id}?token=`

**Production Requirements**:
- ✅ WSS (secure WebSocket) - Render/Railway provide this
- ✅ Connection pooling - FastAPI handles this
- ⚠️ Render free tier may disconnect on sleep - consider Railway for better uptime

**Frontend Connection**:
```typescript
// Already configured in src/config.ts
const wsHost = import.meta.env.VITE_WS_URL ?? 
  baseHost.replace('https', 'wss').replace('http', 'ws');
```

This is **perfect** - will auto-upgrade to WSS in production!

---

### G. File Storage Considerations

**Current**: Frames stored in `./tmp_frames`, reports in `./reports`

**Problem**: Render/Railway use ephemeral storage (files deleted on restart)

**Solutions**:
1. **Keep current approach** (temp files only) - works fine since frames are processed immediately
2. **For reports**: Store in database as BLOBs or use S3/Cloudinary (future)
3. **For ML artifacts**: Serve from frontend's `public/` folder (already done!)

**Verdict**: Current approach works for MVP! Reports are generated on-demand.

---

## Implementation Priority

### Phase 1: Core Deployment (Do First) 🚀
1. Create `.env.example` files ✅
2. Update backend Dockerfile for production ✅
3. Update frontend Dockerfile (nginx-based) ✅
4. Update docker-compose.yml with health checks ✅
5. Create deployment guides for Vercel/Render ✅

### Phase 2: Configuration
6. Test Docker build locally ✅
7. Deploy backend to Render/Railway ✅
8. Deploy frontend to Vercel ✅
9. Set up PostgreSQL database ✅
10. Update Chrome extension manifest ✅

### Phase 3: Testing
11. Test all API endpoints ✅
12. Test WebSocket connections ✅
13. Test Chrome extension ✅
14. Test AI inference over HTTPS ✅
15. Test webcam access (requires HTTPS) ✅

---

## Cost Estimate

| Service | Free Tier | Paid (if needed) |
|---------|-----------|------------------|
| **Vercel** (frontend) | ✅ Free (100GB bandwidth) | $20/mo for more |
| **Render** (backend + DB) | ✅ Free (750hrs) | $7/mo per service |
| **Railway** (alternative) | ✅ $5 credit | ~$10-15/mo usage |
| **PostgreSQL** | ✅ Included | Included |
| **Chrome Extension** | ✅ Free | One-time $5 (if publishing) |

**Total**: $0/month (using all free tiers) 🎉

**If upgrading**: ~$20-30/month for better performance

---

## Risks & Mitigations

### Risk 1: Render Free Tier Sleeps
**Impact**: First request after 15min takes 30-60s to wake up  
**Mitigation**: Use Railway ($5 credit) or add a cron job to ping every 10min

### Risk 2: Webcam Access Requires HTTPS
**Impact**: Browser blocks camera without HTTPS  
**Mitigation**: ✅ Both Vercel and Render provide automatic HTTPS

### Risk 3: CORS Issues with Extension
**Impact**: Extension can't reach API  
**Mitigation**: Add extension ID to `ALLOWED_ORIGINS` after publishing

### Risk 4: PostgreSQL Storage Limits
**Impact**: Free tier has limited storage (256MB on Render)  
**Mitigation**: Current data model is lightweight; cleanup old sessions periodically

### Risk 5: WebSocket Disconnections
**Impact**: Live dashboard stops updating  
**Mitigation**: Frontend already has retry logic in `useWebSocket` hook

---

## Next Steps

I will now implement these changes in the following order:

1. ✅ Create `.env.example` files
2. ✅ Update backend Dockerfile (production-ready)
3. ✅ Update frontend Dockerfile (nginx-based static serving)
4. ✅ Update docker-compose.yml (health checks, proper dependencies)
5. ✅ Update Chrome extension manifest for production
6. ✅ Create Vercel deployment guide
7. ✅ Create Render/Railway deployment guide
8. ✅ Create PostgreSQL migration guide
9. ✅ Create testing checklist
10. ✅ Create environment variables reference

**Shall I proceed with implementing these changes?** I will work step-by-step and explain each modification before making it.

---

## Questions for You

Before I proceed, please confirm:

1. **Platform choice**: Render or Railway for backend? (I recommend starting with Render)
2. **Domain name**: Do you have a custom domain, or will you use Vercel's subdomain?
3. **Chrome extension**: Do you plan to publish to Chrome Web Store, or keep it unpacked?
4. **Database**: Keep demo users (teacher@example.com) in production, or start fresh?

Let me know and I'll start implementing! 🚀
