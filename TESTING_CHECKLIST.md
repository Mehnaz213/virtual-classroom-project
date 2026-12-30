# Focus Mate - Production Testing Checklist

## Overview
Complete this checklist after deploying to Render and Vercel to ensure all features work correctly in production.

**Test URLs**:
- Frontend: `https://your-app.vercel.app`
- Backend API: `https://your-backend.onrender.com/docs`
- Backend Health: `https://your-backend.onrender.com/api/auth/me`

---

## 1. Backend API Tests

### 1.1 Health Check
- [ ] Visit: `https://your-backend.onrender.com/docs`
- [ ] Should show FastAPI Swagger UI
- [ ] No errors in page

### 1.2 Database Connection
- [ ] In Swagger UI, try GET `/api/auth/me` (without auth)
- [ ] Should return `{"detail": "Not authenticated"}`
- [ ] Means: Backend is running, database connected ✅

### 1.3 Authentication Endpoints
- [ ] Try POST `/api/auth/register`
- [ ] Create test teacher account
- [ ] Should return success (201 status)
- [ ] Try POST `/api/auth/login/json`
- [ ] Should return JWT token ✅

### 1.4 Protected Endpoints
- [ ] Copy JWT token from login response
- [ ] Click **Authorize** button (top right in Swagger)
- [ ] Enter: `Bearer YOUR_TOKEN`
- [ ] Try GET `/api/auth/me`
- [ ] Should return your user info ✅

---

## 2. Frontend Tests

### 2.1 Basic Loading
- [ ] Visit: `https://your-app.vercel.app`
- [ ] Page loads without errors
- [ ] No console errors (press F12)
- [ ] Focus Mate logo/branding displays correctly

### 2.2 Registration
- [ ] Click **"Register"** link
- [ ] Fill form:
  - Email: `teacher@test.com`
  - Password: `SecurePass123!`
  - Full Name: `Test Teacher`
  - Role: **Teacher**
- [ ] Click **"Register"**
- [ ] Should redirect to teacher dashboard ✅

### 2.3 Login
- [ ] Logout if logged in
- [ ] Click **"Login"**
- [ ] Enter credentials from registration
- [ ] Click **"Login"**
- [ ] Should redirect to appropriate dashboard ✅

### 2.4 Teacher Dashboard
- [ ] See teacher dashboard
- [ ] "Create Session" button visible
- [ ] "My Sessions" section loads
- [ ] No console errors

### 2.5 Student Dashboard
- [ ] Logout, login as student
- [ ] See student dashboard
- [ ] "Join Session" input visible
- [ ] "My Sessions" section loads

---

## 3. Classroom Session Tests

### 3.1 Create Session (Teacher)
- [ ] Login as teacher
- [ ] Click **"Create Session"** (or similar)
- [ ] Fill in:
  - Session name: `Test Class`
  - Duration: 30 minutes
- [ ] Click **"Create"**
- [ ] Should show success message
- [ ] Session code displayed (e.g., `ABC123`) ✅

### 3.2 Join Session (Student)
- [ ] Open new browser tab (or incognito)
- [ ] Login as student: `student@test.com`
- [ ] Enter session code from teacher
- [ ] Click **"Join Session"**
- [ ] Should redirect to session view ✅

### 3.3 Lock Mode
- [ ] Teacher: Toggle **"Lock Mode"** on
- [ ] Student: Try to navigate away or switch tabs
- [ ] Should see lock mode warning
- [ ] Teacher dashboard: Shows lock violations ✅

---

## 4. AI Attention Detection Tests

### 4.1 Webcam Access
- [ ] Student in session
- [ ] Click **"Enable Camera"** (or auto-starts)
- [ ] Browser asks for camera permission
- [ ] Grant permission
- [ ] Video feed displays ✅

**Note**: Webcam requires HTTPS - Vercel provides this automatically!

### 4.2 Face Detection
- [ ] Camera active
- [ ] Face detection starts (see labels)
- [ ] Try different poses:
  - [ ] Look at camera → Label: **FOCUSED** or **ENGAGED**
  - [ ] Look left → Label: **LOOKING_LEFT**
  - [ ] Look right → Label: **LOOKING_RIGHT**
  - [ ] Look up → Label: **LOOKING_UP**
  - [ ] Close eyes briefly → Label: **SLEEPY**
  - [ ] Turn away → Label: **NO_FACE**
- [ ] Labels update in real-time ✅

### 4.3 Calibration
- [ ] Click **"Run Calibration"** button
- [ ] Follow on-screen instructions
- [ ] Look at different positions when prompted
- [ ] Calibration completes
- [ ] Accuracy should improve after calibration ✅

---

## 5. Real-Time Features Tests

### 5.1 WebSocket Connection
- [ ] Open browser console (F12)
- [ ] Look for: `WebSocket connection established` or similar
- [ ] No WebSocket errors
- [ ] Connection to: `wss://your-backend.onrender.com/ws/...` ✅

### 5.2 Live Dashboard Updates (Teacher)
- [ ] Teacher has dashboard open
- [ ] Student joins session
- [ ] Dashboard shows new student immediately (no refresh) ✅
- [ ] Attention labels update in real-time
- [ ] Timeline chart updates live

### 5.3 Live Alerts
- [ ] Student switches tabs or looks away
- [ ] Teacher dashboard: Alert appears immediately
- [ ] Alert shows: Student name, action, timestamp ✅

---

## 6. Chrome Extension Tests

### 6.1 Extension Loading
- [ ] Chrome: `chrome://extensions`
- [ ] Find **Focus Mate Extension**
- [ ] Status: Enabled ✅
- [ ] No errors shown

### 6.2 Configuration
- [ ] Click extension icon
- [ ] Popup opens
- [ ] Fields visible:
  - API Base
  - JWT Token
  - Session ID
  - Attendance ID
- [ ] No errors in popup ✅

### 6.3 Get Configuration Values
- [ ] Login as student on Vercel app
- [ ] Join session
- [ ] Get JWT token:
  - Press F12 → Application → Local Storage
  - Copy `vc_token` value
- [ ] Get Attendance ID:
  - Ask teacher to open dashboard
  - Teacher copies student's `attendance_id`
- [ ] Get Session ID: (from URL or teacher)

### 6.4 Configure Extension
- [ ] Click extension icon
- [ ] Fill fields:
  - API Base: `https://your-backend.onrender.com/api`
  - JWT Token: (paste from above)
  - Session ID: (number)
  - Attendance ID: (number)
- [ ] Click **"Save"**
- [ ] Status: "Config saved. Tab switches will be counted." ✅

### 6.5 Tab Switch Detection
- [ ] With extension configured
- [ ] Switch to another tab
- [ ] Extension badge increments (shows number) ✅
- [ ] Switch back to Focus Mate tab
- [ ] Teacher dashboard: Shows tab switch event
- [ ] Tab count increments ✅

### 6.6 Lock Mode Violations
- [ ] Teacher enables lock mode
- [ ] Student (with extension) tries to switch tabs
- [ ] Extension badge turns red ✅
- [ ] Lock violation count increments
- [ ] Teacher dashboard: Shows lock violation alert ✅

---

## 7. Reports & Export Tests

### 7.1 Generate Report
- [ ] Teacher dashboard
- [ ] Session with some activity
- [ ] Click **"Download Report"** or **"Export"**
- [ ] Choose format: CSV or PDF
- [ ] Download starts ✅

### 7.2 CSV Report
- [ ] Open downloaded CSV
- [ ] Contains columns:
  - Student name
  - Attendance time
  - Label breakdown (focused, distracted, etc.)
  - Tab switch count
- [ ] Data looks correct ✅

### 7.3 PDF Report
- [ ] Open downloaded PDF
- [ ] Contains:
  - Session info
  - Student list
  - Attention statistics
  - Charts/graphs
- [ ] Formatted properly ✅

---

## 8. CORS & Security Tests

### 8.1 CORS Working
- [ ] Frontend can call backend APIs
- [ ] No CORS errors in console
- [ ] All API requests succeed ✅

### 8.2 HTTPS Enforcement
- [ ] Frontend URL: `https://...` (not http)
- [ ] Backend URL: `https://...` (not http)
- [ ] WebSocket: `wss://...` (not ws)
- [ ] Browser shows padlock icon 🔒 ✅

### 8.3 JWT Expiration
- [ ] Wait 60 minutes (or change expiry to 5 min for testing)
- [ ] Try making API request
- [ ] Should return: "Token expired"
- [ ] Logout and login again works ✅

---

## 9. Performance Tests

### 9.1 First Load
- [ ] Visit frontend URL in incognito mode
- [ ] Page loads in < 5 seconds
- [ ] No visible lag or freezing ✅

### 9.2 Backend Wake-Up (Render Free Tier)
- [ ] Wait 15 minutes without accessing backend
- [ ] Make API request
- [ ] First request slow (30-60s) - this is normal ⚠️
- [ ] Subsequent requests fast ✅

### 9.3 AI Inference Performance
- [ ] Enable camera in session
- [ ] Face detection runs smoothly
- [ ] No lag in video feed
- [ ] Labels update at reasonable speed ✅

---

## 10. Error Handling Tests

### 10.1 Network Errors
- [ ] Disconnect internet
- [ ] Try logging in
- [ ] Should show: "Network error" or similar
- [ ] Reconnect internet
- [ ] Retry → works ✅

### 10.2 Invalid Credentials
- [ ] Try logging in with wrong password
- [ ] Should show: "Invalid credentials"
- [ ] Does not expose which field is wrong (security) ✅

### 10.3 Missing Camera Permission
- [ ] Deny camera permission
- [ ] Should show error message
- [ ] Instructions to enable camera
- [ ] Grant permission → works ✅

---

## 11. Mobile Tests (Optional)

### 11.1 Responsive Design
- [ ] Open frontend on mobile browser
- [ ] Login page looks good
- [ ] Dashboard adapts to screen size
- [ ] Buttons are tappable ✅

### 11.2 Mobile Camera
- [ ] Join session on mobile
- [ ] Enable camera
- [ ] Face detection works (may be slower)
- [ ] Labels display correctly ✅

---

## 12. Browser Compatibility

Test on multiple browsers:

### Chrome
- [ ] All features work
- [ ] Chrome extension works
- [ ] No console errors ✅

### Firefox
- [ ] Login works
- [ ] Dashboard loads
- [ ] Camera works
- [ ] WebSocket works
- [ ] (Extension not needed) ✅

### Safari
- [ ] Login works
- [ ] Dashboard loads
- [ ] Camera permission flow
- [ ] WebSocket works ✅

### Edge
- [ ] All features work
- [ ] Chrome extension works (Edge uses Chromium)
- [ ] No console errors ✅

---

## 13. Database Tests

### 13.1 Data Persistence
- [ ] Create session
- [ ] Close browser
- [ ] Reopen and login
- [ ] Session still exists ✅

### 13.2 Multiple Users
- [ ] Create 5 students
- [ ] All join same session
- [ ] Teacher dashboard shows all 5
- [ ] No data loss or conflicts ✅

---

## 14. Cleanup & Maintenance Tests

### 14.1 Logout
- [ ] Click logout button
- [ ] Redirects to login page
- [ ] Cannot access protected pages
- [ ] Token cleared from storage ✅

### 14.2 Session End
- [ ] Teacher ends session
- [ ] Students notified
- [ ] Session marked as ended
- [ ] Cannot rejoin ended session ✅

---

## Common Issues & Fixes

### Issue: "CORS policy blocked"
**Fix**: Update backend `ALLOWED_ORIGINS` to include Vercel URL

### Issue: "Network request failed"
**Fix**: Check backend is running (may need to wake up Render)

### Issue: "WebSocket connection failed"
**Fix**: Verify backend supports WebSocket (Render does)

### Issue: Camera not working
**Fix**: Requires HTTPS (Vercel provides) + user permission

### Issue: Extension not sending events
**Fix**: Verify all 4 fields (API, token, sessionId, attendanceId) are filled

---

## Success Criteria

All tests passed → **Ready for Production! 🎉**

If any test fails:
1. Check error messages in console (F12)
2. Check backend logs in Render dashboard
3. Verify environment variables are correct
4. Review deployment guides
5. Test locally first to isolate issue

---

## Testing Tools

### Browser DevTools
- Press **F12**
- **Console**: See errors and logs
- **Network**: See API requests
- **Application**: See LocalStorage, tokens

### Backend Logs
- Render Dashboard → Logs tab
- Real-time application logs

### Database Check
- Render → PostgreSQL → Connect
- Run queries to verify data

---

## Load Testing (Optional)

For stress testing:

```bash
# Install Apache Bench
apt-get install apache2-utils

# Test login endpoint
ab -n 100 -c 10 https://your-backend.onrender.com/api/auth/me
```

**Note**: Render free tier has limited resources - don't overload!

---

## Automated Testing (Future)

Consider adding:
- Cypress for E2E tests
- Jest for unit tests
- GitHub Actions for CI/CD

---

**Next Steps After Testing**

✅ All tests passed → Share with users!  
⚠️ Some tests failed → Review docs, check logs, fix issues  
❌ Many tests failed → Verify deployment steps completed correctly

---

## Support Checklist

Before asking for help:
- [ ] Checked browser console for errors
- [ ] Checked backend logs in Render
- [ ] Verified environment variables
- [ ] Tested locally (works/doesn't work)
- [ ] Reviewed relevant deployment guide
- [ ] Included error messages in support request

---

**🎯 Test thoroughly, deploy confidently!**
