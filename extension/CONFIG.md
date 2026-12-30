# Chrome Extension - Production Configuration Guide

## Overview
The Focus Mate Chrome Extension tracks tab switches and communicates with your backend API. After deployment, you need to update the extension configuration to use production URLs.

---

## Configuration Steps

### Step 1: Update Default API URL in Code

**File**: `extension/background.js`

Find this line near the top:
```javascript
const DEFAULT_API_BASE = 'http://localhost:8000/api';
```

**Change to your production URL**:
```javascript
const DEFAULT_API_BASE = 'https://your-backend.onrender.com/api';
```

Replace `your-backend.onrender.com` with your actual Render backend URL.

---

### Step 2: Update Manifest Host Permissions

**File**: `extension/manifest.json`

Find the `host_permissions` section:
```json
"host_permissions": [
  "http://localhost:8000/*",
  "https://localhost:8000/*",
  "<all_urls>"
]
```

**Add your production URLs**:
```json
"host_permissions": [
  "http://localhost:8000/*",
  "https://localhost:8000/*",
  "https://your-backend.onrender.com/*",
  "https://your-app.vercel.app/*",
  "<all_urls>"
]
```

---

### Step 3: Reload Extension in Chrome

After making changes:

1. Open Chrome: `chrome://extensions`
2. Find "Focus Mate Extension"
3. Click the **Reload** button (circular arrow icon)
4. Verify no errors appear

---

## Using the Extension

### For Students:

1. **Login to Focus Mate**: Open your Vercel app and login as a student
2. **Join a Session**: Enter teacher's session code
3. **Get JWT Token**: 
   - Press F12 to open DevTools
   - Go to **Application** tab → **Local Storage** → Your Vercel URL
   - Copy the value of `vc_token`
4. **Get Attendance ID**:
   - Ask teacher to open their dashboard
   - Teacher finds your name and copies your `attendance_id`
5. **Configure Extension**:
   - Click the Focus Mate extension icon
   - Fill in:
     - **API Base**: `https://your-backend.onrender.com/api`
     - **JWT Token**: Paste the `vc_token`
     - **Session ID**: The session number (from URL or teacher)
     - **Attendance ID**: From step 4
   - Click **Save**
6. **Verify**: Status should show "Config saved. Tab switches will be counted."

---

## Production URLs Quick Reference

After deploying, fill these in:

| Item | Value |
|------|-------|
| **Backend API** | `https://__________.onrender.com/api` |
| **Frontend App** | `https://__________.vercel.app` |
| **WebSocket** | `wss://__________.onrender.com` |

---

## Troubleshooting

### "Failed to send tab-switch event"
- Check API Base URL is correct (must end with `/api`)
- Verify JWT token is valid (not expired)
- Check backend is running (visit API URL in browser)
- Look at browser DevTools Console for error details

### "Not configured, skipping event"
- One or more required fields (token, sessionId, attendanceId) are missing
- Click extension icon and verify all fields are filled

### Badge not updating
- Reload the extension
- Check if lock mode is enabled (badge turns red)
- Verify backend is receiving requests (check Render logs)

---

## Security Notes

1. **JWT tokens expire**: Students need to get new tokens when they expire (60min default)
2. **Clear tokens**: Use "Clear" button in extension popup after each session
3. **Private use**: This extension is for personal testing - not published to Chrome Web Store
4. **HTTPS only**: Extension only works with HTTPS URLs in production (Vercel/Render provide this)

---

## Developer Notes

The extension:
- Uses `chrome.storage.local` for persistent configuration
- Implements retry queue for failed requests (exponential backoff)
- Throttles events to prevent spam (1500ms between events)
- Detects lock mode violations and regular tab switches separately
- Works offline (queues events and retries when connection restored)
