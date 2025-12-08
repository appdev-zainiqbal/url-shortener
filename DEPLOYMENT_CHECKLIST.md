# Deployment Checklist - Free Platforms

## ✅ Pre-Deployment Setup

### 1. Code Preparation
- [x] All hardcoded URLs replaced with environment variables
- [x] API config file created (`frontend/app/api/config.ts`)
- [x] CORS configured for production
- [x] Code pushed to GitHub

### 2. Database Setup (Supabase)
- [ ] Create account at https://supabase.com
- [ ] Create new project
- [ ] Get connection string from Settings → Database
- [ ] Copy `DATABASE_URL` (format: `postgresql://postgres:xxx@xxx.supabase.co:5432/postgres`)

### 3. Redis Setup (Upstash)
- [ ] Create account at https://upstash.com
- [ ] Create Redis database
- [ ] Get Redis URL from dashboard
- [ ] Copy `REDIS_URL` (format: `redis://default:xxx@xxx.upstash.io:6379`)

---

## 🚀 Backend Deployment (Render)

### Step 1: Create Render Account
- [ ] Sign up at https://render.com
- [ ] Connect GitHub account

### Step 2: Create Web Service
- [ ] Click "New +" → "Web Service"
- [ ] Connect your GitHub repository
- [ ] Configure:
  - **Name**: `url-shortener-backend`
  - **Environment**: `Docker`
  - **Region**: Choose closest
  - **Branch**: `main`
  - **Root Directory**: `backend` (if deploying from monorepo)
  - **Dockerfile Path**: `Dockerfile` (or `./backend/Dockerfile` if root)
  - **Docker Context**: `.` (or `./backend`)

### Step 3: Environment Variables
Add these in Render dashboard:
```
DATABASE_URL=postgresql://postgres:xxx@xxx.supabase.co:5432/postgres
REDIS_URL=redis://default:xxx@xxx.upstash.io:6379
SECRET_KEY=generate-random-32-character-secret-here
PORT=8000
PYTHONUNBUFFERED=1
ALLOWED_ORIGINS=https://your-app.vercel.app,http://localhost:3000
```

### Step 4: Deploy
- [ ] Click "Create Web Service"
- [ ] Wait for build to complete
- [ ] Note the URL: `https://url-shortener-backend.onrender.com`

### Step 5: Test Backend
- [ ] Visit: `https://your-backend.onrender.com/health`
- [ ] Should return: `{"status": "healthy", "database": "connected"}`

---

## 🌐 Frontend Deployment (Vercel)

### Step 1: Create Vercel Account
- [ ] Sign up at https://vercel.com
- [ ] Connect GitHub account

### Step 2: Import Project
- [ ] Click "Add New" → "Project"
- [ ] Import your GitHub repository
- [ ] Configure:
  - **Framework Preset**: Next.js
  - **Root Directory**: `frontend`
  - **Build Command**: `npm run build` (auto-detected)
  - **Output Directory**: `.next` (auto-detected)
  - **Install Command**: `npm install` (auto-detected)

### Step 3: Environment Variables
Add in Vercel dashboard:
```
NEXT_PUBLIC_API_URL=https://your-backend.onrender.com
```

### Step 4: Deploy
- [ ] Click "Deploy"
- [ ] Wait for build (2-3 minutes)
- [ ] Note the URL: `https://your-app.vercel.app`

### Step 5: Update Backend CORS
Go back to Render, update environment variable:
```
ALLOWED_ORIGINS=https://your-app.vercel.app,http://localhost:3000
```

Restart backend service in Render.

---

## 🐳 Docker Hub (Optional - For Docker Image Hosting)

### Step 1: Create Docker Hub Account
- [ ] Sign up at https://hub.docker.com

### Step 2: Build and Push Images

**Backend:**
```bash
cd backend
docker build -t yourusername/url-shortener-backend:latest .
docker login
docker push yourusername/url-shortener-backend:latest
```

**Frontend:**
```bash
cd frontend
docker build -t yourusername/url-shortener-frontend:latest .
docker push yourusername/url-shortener-frontend:latest
```

### Step 3: Use in docker-compose
```yaml
services:
  backend:
    image: yourusername/url-shortener-backend:latest
```

---

## 📝 Environment Variables Summary

### Backend (Render)
```env
DATABASE_URL=postgresql://postgres:xxx@xxx.supabase.co:5432/postgres
REDIS_URL=redis://default:xxx@xxx.upstash.io:6379
SECRET_KEY=your-random-secret-key-32-chars
PORT=8000
PYTHONUNBUFFERED=1
ALLOWED_ORIGINS=https://your-app.vercel.app,http://localhost:3000
```

### Frontend (Vercel)
```env
NEXT_PUBLIC_API_URL=https://your-backend.onrender.com
```

---

## 🧪 Testing After Deployment

### 1. Test Frontend
- [ ] Visit: `https://your-app.vercel.app`
- [ ] Should see login page

### 2. Test Backend
- [ ] Visit: `https://your-backend.onrender.com/health`
- [ ] Should return health status

### 3. Test Registration
- [ ] Register new user
- [ ] Should redirect to login

### 4. Test Login
- [ ] Login with credentials
- [ ] Should redirect to dashboard

### 5. Test URL Creation
- [ ] Create short URL
- [ ] Should appear in table

### 6. Test Redirect
- [ ] Click short URL
- [ ] Should redirect to original URL

### 7. Test Click Tracking
- [ ] Open short URL multiple times
- [ ] Check dashboard - clicks should increment

---

## 🆓 Free Tier Limits & Considerations

### Render (Backend)
- ⚠️ **750 hours/month** (enough for one service)
- ⚠️ **Spins down after 15 min** inactivity
- ⚠️ **First request after spin-down is slow** (cold start)
- ✅ **Auto-deploys** from Git
- ✅ **Free SSL** certificate

**Tip**: First request might take 30-60 seconds after inactivity.

### Vercel (Frontend)
- ✅ **Unlimited deployments**
- ✅ **100GB bandwidth/month**
- ✅ **Always-on** (no spin-down)
- ✅ **Automatic SSL**
- ✅ **Global CDN**

### Supabase (Database)
- ✅ **500MB database** storage
- ✅ **2GB bandwidth**
- ✅ **Unlimited API requests**
- ✅ **Free SSL**

### Upstash (Redis)
- ✅ **10,000 commands/day**
- ✅ **256MB storage**
- ✅ **Global replication**
- ⚠️ **Rate limiting** on free tier

---

## 🔧 Troubleshooting

### Backend Not Starting
```bash
# Check Render logs
# Common issues:
- DATABASE_URL wrong format
- Redis URL incorrect
- Missing SECRET_KEY
```

### Frontend Can't Connect
```bash
# Check:
- NEXT_PUBLIC_API_URL is set correctly
- Backend is running (check Render)
- CORS is configured correctly
```

### Database Connection Failed
```bash
# Verify:
- DATABASE_URL format is correct
- Supabase project is active
- Connection string includes password
```

### CORS Errors
```bash
# Update ALLOWED_ORIGINS in Render:
ALLOWED_ORIGINS=https://your-app.vercel.app
```

---

## 🎯 Quick Deploy Command Reference

```bash
# 1. Push code to GitHub
git add .
git commit -m "Ready for deployment"
git push origin main

# 2. Render will auto-deploy backend
# 3. Vercel will auto-deploy frontend
# 4. Test both URLs
```

---

## 📊 Monitoring

### Render Dashboard
- View logs: https://dashboard.render.com
- Check service status
- View build logs
- Monitor resource usage

### Vercel Dashboard
- View deployments: https://vercel.com/dashboard
- Check build logs
- View analytics
- Monitor performance

---

## 🔄 Updates & Redeployment

### After Code Changes
```bash
# 1. Make changes locally
# 2. Commit and push
git add .
git commit -m "Update feature"
git push origin main

# 3. Render and Vercel auto-deploy
# 4. Wait 2-3 minutes
# 5. Test updated features
```

---

## ✅ Final Checklist

- [ ] Backend deployed and healthy
- [ ] Frontend deployed and accessible
- [ ] Database connected
- [ ] Redis connected
- [ ] Authentication working
- [ ] URL creation working
- [ ] Redirect working
- [ ] Click tracking working
- [ ] QR codes generating
- [ ] Analytics displaying

**Your app is now live on free tier! 🎉**

