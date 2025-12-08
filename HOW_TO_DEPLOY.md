# How to Deploy - Quick Visual Guide

## 🎯 Recommended Free Stack

```
┌─────────────────────────────────────────────────┐
│              YOUR DEPLOYMENT                     │
├─────────────────────────────────────────────────┤
│                                                 │
│  Frontend (Vercel)                              │
│  └─ https://your-app.vercel.app                 │
│     Next.js - Always On ✅                      │
│                                                 │
│  Backend (Render)                               │
│  └─ https://your-backend.onrender.com           │
│     FastAPI - Auto-deploy ✅                    │
│                                                 │
│  Database (Supabase)                            │
│  └─ PostgreSQL - Free Tier ✅                   │
│                                                 │
│  Cache (Upstash)                                │
│  └─ Redis - Free Tier ✅                        │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## 🚀 5-Step Deployment Process

### Step 1: Set Up Databases (10 minutes)

**PostgreSQL (Supabase):**
1. Go to https://supabase.com
2. Create account → New Project
3. Copy `DATABASE_URL` from Settings → Database

**Redis (Upstash):**
1. Go to https://upstash.com
2. Create account → Create Database
3. Copy `REDIS_URL` from dashboard

---

### Step 2: Deploy Backend (15 minutes)

**Render.com:**
1. Sign up → Connect GitHub
2. New → Web Service
3. Connect your repo
4. Settings:
   - **Environment**: Docker
   - **Dockerfile**: `./backend/Dockerfile`
   - **Root Directory**: `backend`
5. Add Environment Variables:
   ```
   DATABASE_URL=from_supabase
   REDIS_URL=from_upstash
   SECRET_KEY=random-32-chars
   PORT=8000
   ALLOWED_ORIGINS=https://your-app.vercel.app
   ```
6. Deploy → Wait 5-10 minutes
7. Copy your backend URL

---

### Step 3: Deploy Frontend (10 minutes)

**Vercel.com:**
1. Sign up → Connect GitHub
2. Import Project → Select repo
3. Settings:
   - **Root Directory**: `frontend`
   - **Framework**: Next.js (auto)
4. Add Environment Variable:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.onrender.com
   ```
5. Deploy → Wait 2-3 minutes
6. Copy your frontend URL

---

### Step 4: Update Backend CORS (2 minutes)

Go back to Render → Environment Variables:
- Update `ALLOWED_ORIGINS` with your Vercel URL
- Restart service

---

### Step 5: Test Everything (5 minutes)

✅ Visit frontend URL → Should see login page
✅ Register → Should work
✅ Login → Should redirect to dashboard
✅ Create URL → Should work
✅ Click short URL → Should redirect
✅ Check clicks → Should increment

---

## 🐳 Docker Hub Deployment (Optional)

If you want to publish Docker images:

```bash
# Backend
cd backend
docker build -t yourusername/url-shortener-backend .
docker push yourusername/url-shortener-backend

# Frontend  
cd frontend
docker build -t yourusername/url-shortener-frontend .
docker push yourusername/url-shortener-frontend
```

Then others can use:
```yaml
image: yourusername/url-shortener-backend:latest
```

---

## 📋 Quick Command Reference

```bash
# Local testing
docker-compose up

# Push to GitHub (triggers auto-deploy)
git add .
git commit -m "Deploy to production"
git push origin main

# Check deployment status
# Render: https://dashboard.render.com
# Vercel: https://vercel.com/dashboard
```

---

## 🔗 Your Deployed URLs

After deployment, you'll have:

- **Frontend**: `https://your-app.vercel.app`
- **Backend**: `https://your-backend.onrender.com`
- **API Docs**: `https://your-backend.onrender.com/docs`

---

## ⚡ Quick Start Script

Create `deploy.sh`:

```bash
#!/bin/bash
echo "🚀 Deploying URL Shortener..."
git add .
git commit -m "Production deployment"
git push origin main
echo "✅ Code pushed! Render and Vercel will auto-deploy."
```

---

**That's it! Your app will be live in ~30 minutes!** 🎉

For detailed instructions, see:
- `FREE_DEPLOYMENT_GUIDE.md` - Complete guide
- `DEPLOYMENT_CHECKLIST.md` - Step-by-step checklist

