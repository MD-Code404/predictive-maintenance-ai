# Deployment Guide

## Frontend: Vercel (FREE)

### Step 1: Sign Up
1. Go to https://vercel.com
2. Click "Sign Up" → "Continue with GitHub"
3. Authorize Vercel

### Step 2: Import Project
1. Click "Add New" → "Project"
2. Find `predictive-maintenance-ai` repository
3. Click "Import"

### Step 3: Configure
- **Framework Preset**: Vite
- **Root Directory**: `frontend`
- **Build Command**: `npm run build`
- **Output Directory**: `dist`

### Step 4: Environment Variables
Add these in Vercel dashboard:
```
VITE_API_URL=https://your-railway-backend-url.railway.app
```

### Step 5: Deploy
Click "Deploy" - wait 2-3 minutes

Your frontend URL: `https://predictive-maintenance-ai.vercel.app`

---

## Backend: Railway (FREE $5 Credit)

### Step 1: Sign Up
1. Go to https://railway.app
2. Click "Login" → "GitHub"
3. Authorize Railway

### Step 2: New Project
1. Click "New Project"
2. Select "Deploy from GitHub repo"
3. Find `predictive-maintenance-ai`

### Step 3: Configure
1. After import, click on the service
2. Go to "Settings"
3. Set **Root Directory**: `backend`

### Step 4: Environment Variables
In Railway dashboard, add:
```
PORT=8000
DEBUG=false
CORS_ORIGINS=["https://predictive-maintenance-ai.vercel.app"]
```

### Step 5: Deploy
Railway auto-deploys. Wait 3-5 minutes.

Your backend URL: `https://predictive-maintenance-ai-production.railway.app`

---

## Connect Frontend to Backend

After both are deployed:

1. Go to Vercel → Your Project → Settings → Environment Variables
2. Update `VITE_API_URL` with your Railway URL
3. Redeploy frontend

---

## Test Deployment

1. Open your Vercel URL
2. You should see the dashboard
3. Data should update in real-time

---

## Troubleshooting

### Frontend shows "Disconnected"
- Check Railway backend is running
- Verify CORS_ORIGINS includes your Vercel URL

### No data appearing
- Check Railway logs for errors
- Verify backend /api/health returns OK

### WebSocket not connecting
- Railway supports WebSocket
- Check browser console for errors
