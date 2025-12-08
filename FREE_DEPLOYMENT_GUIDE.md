# Free Platform Deployment Guide

Complete guide for deploying URL Shortener on free hosting platforms.

## 🆓 Free Platform Options

### Recommended Stack (All Free)
- **Frontend**: Vercel (Next.js optimized)
- **Backend**: Render or Railway (Docker support)
- **PostgreSQL**: Supabase (free tier)
- **Redis**: Upstash (free tier)

---

## Option 1: Vercel + Render + Supabase + Upstash (Recommended)

### Step 1: Deploy PostgreSQL (Supabase - FREE)

1. **Sign up**: https://supabase.com
2. **Create new project**
3. **Get connection string**:
   - Go to Settings → Database
   - Copy "Connection string" (URI format)
   - Example: `postgresql://postgres:[PASSWORD]@db.xxx.supabase.co:5432/postgres`

**Free Tier:**
- ✅ 500MB database
- ✅ Unlimited API requests
- ✅ Free SSL

---

### Step 2: Deploy Redis (Upstash - FREE)

1. **Sign up**: https://upstash.com
2. **Create Redis database**
3. **Get Redis URL**:
   - Copy "REST URL" or "Redis URL"
   - Example: `redis://default:xxx@xxx.upstash.io:6379`

**Free Tier:**
- ✅ 10,000 commands/day
- ✅ 256MB storage
- ✅ Global replication

---

### Step 3: Deploy Backend (Render - FREE)

1. **Sign up**: https://render.com
2. **Create New Web Service**
3. **Connect GitHub repository**
4. **Configure**:
   ```
   Name: url-shortener-backend
   Environment: Docker
   Dockerfile Path: ./backend/Dockerfile
   Docker Context: ./backend
   Build Command: (auto-detected)
   Start Command: (auto-detected)
   ```

5. **Environment Variables**:
   ```
   DATABASE_URL=postgresql://postgres:xxx@db.xxx.supabase.co:5432/postgres
   REDIS_URL=redis://default:xxx@xxx.upstash.io:6379
   SECRET_KEY=your-secret-key-here
   PORT=8000
   ```

6. **Deploy**: Click "Create Web Service"

**Free Tier:**
- ✅ 750 hours/month
- ✅ Auto-deploy from Git
- ✅ Free SSL

**Important**: Render free tier spins down after 15 min inactivity. Upgrade to paid for always-on.

---

### Step 4: Deploy Frontend (Vercel - FREE)

1. **Sign up**: https://vercel.com
2. **Import Git Repository**
3. **Configure**:
   ```
   Framework Preset: Next.js
   Root Directory: ./frontend
   Build Command: npm run build
   Output Directory: .next
   ```

4. **Environment Variables**:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.onrender.com
   ```

5. **Deploy**: Click "Deploy"

**Free Tier:**
- ✅ Unlimited deployments
- ✅ Automatic SSL
- ✅ Global CDN
- ✅ Always-on

---

## Option 2: Railway (All-in-One - FREE TRIAL)

Railway can host everything with Docker Compose.

### Step 1: Sign up
https://railway.app (Free $5 credit, then paid)

### Step 2: Create Project from GitHub

1. Connect GitHub repository
2. Select "Deploy from GitHub repo"
3. Railway auto-detects docker-compose.yml

### Step 3: Add Services

**PostgreSQL:**
- Click "New" → "Database" → "PostgreSQL"
- Railway provides connection string automatically

**Redis:**
- Click "New" → "Database" → "Redis"
- Railway provides connection string automatically

### Step 4: Configure Environment Variables

Railway auto-injects database URLs. Add:
```
SECRET_KEY=your-secret-key-here
NEXT_PUBLIC_API_URL=https://your-app.railway.app
```

**Note**: Railway free trial has $5 credit, then paid. Good for testing.

---

## Option 3: Fly.io (Docker-friendly - FREE)

### Step 1: Install Fly CLI
```bash
curl -L https://fly.io/install.sh | sh
```

### Step 2: Sign up
```bash
fly auth signup
```

### Step 3: Create Apps

**Backend:**
```bash
cd backend
fly launch
# Follow prompts
fly secrets set DATABASE_URL=xxx REDIS_URL=xxx SECRET_KEY=xxx
fly deploy
```

**Frontend:**
```bash
cd frontend
fly launch
fly secrets set NEXT_PUBLIC_API_URL=https://your-backend.fly.dev
fly deploy
```

**Free Tier:**
- ✅ 3 shared-cpu VMs
- ✅ 3GB persistent volumes
- ✅ 160GB outbound data/month

---

## Option 4: Render + Vercel (Simplest)

### Deploy Backend to Render

1. **Create account**: https://render.com
2. **New → Web Service**
3. **Select**: Docker
4. **Repository**: Your GitHub repo
5. **Dockerfile Path**: `./backend/Dockerfile`
6. **Docker Context**: `./backend`
7. **Environment**:
   ```
   DATABASE_URL=postgresql://... (from Supabase)
   REDIS_URL=redis://... (from Upstash)
   SECRET_KEY=your-secret-key
   ```

8. **Auto-Deploy**: Yes

### Deploy Frontend to Vercel

1. **Connect GitHub repo**
2. **Root Directory**: `frontend`
3. **Environment**:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.onrender.com
   ```

---

## 📝 Step-by-Step: Complete Deployment

### Prerequisites Setup

1. **Push code to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/url-shortener.git
   git push -u origin main
   ```

2. **Create .gitignore** (if not exists):
   ```
   .env
   .env.local
   node_modules/
   __pycache__/
   *.pyc
   .DS_Store
   ```

---

### Detailed: Deploy to Render (Backend)

1. **Go to**: https://render.com
2. **Sign up** with GitHub
3. **Click**: "New +" → "Web Service"
4. **Connect**: Your GitHub repository
5. **Settings**:
   - **Name**: `url-shortener-backend`
   - **Region**: Choose closest
   - **Branch**: `main`
   - **Root Directory**: `backend`
   - **Environment**: `Docker`
   - **Dockerfile Path**: `Dockerfile`
   - **Docker Context**: `.` (current directory)

6. **Environment Variables**:
   ```bash
   DATABASE_URL=postgresql://postgres:xxx@xxx.supabase.co:5432/postgres
   REDIS_URL=redis://default:xxx@xxx.upstash.io:6379
   SECRET_KEY=generate-random-secret-key-here
   PORT=8000
   PYTHONUNBUFFERED=1
   ```

7. **Click**: "Create Web Service"

8. **Get Backend URL**: `https://url-shortener-backend.onrender.com`

---

### Detailed: Deploy to Vercel (Frontend)

1. **Go to**: https://vercel.com
2. **Sign up** with GitHub
3. **Import Project** → Select repository
4. **Configure Project**:
   - **Framework Preset**: Next.js
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build` (auto-detected)
   - **Output Directory**: `.next` (auto-detected)

5. **Environment Variables**:
   ```
   NEXT_PUBLIC_API_URL=https://url-shortener-backend.onrender.com
   ```

6. **Click**: "Deploy"

7. **Get Frontend URL**: `https://your-app.vercel.app`

---

### Update Frontend API URLs

**File**: `frontend/app/dashboard/page.tsx` and other API calls

Replace hardcoded URLs:
```typescript
// OLD
'http://localhost:8000'

// NEW (use environment variable)
process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'
```

**Create**: `frontend/app/api/config.ts`
```typescript
export const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
```

Then use:
```typescript
import { API_URL } from '../api/config';
axios.get(`${API_URL}/urls`)
```

---

## 🔧 Configuration Files Needed

### 1. Update Backend CORS for Production

**File**: `backend/app/main.py`

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-app.vercel.app",  # Your Vercel domain
        "http://localhost:3000",  # Local development
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

### 2. Update Frontend Dockerfile for Production

**File**: `frontend/Dockerfile`

```dockerfile
FROM node:18-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM node:18-alpine AS runner
WORKDIR /app

ENV NODE_ENV production

RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs

COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs

EXPOSE 3000

ENV PORT 3000

CMD ["node", "server.js"]
```

**Update**: `frontend/next.config.js` (create if not exists)

```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'standalone',  // For Docker deployment
  reactStrictMode: true,
}

module.exports = nextConfig
```

---

## 🐳 Docker Image Hosting (Docker Hub)

### Step 1: Create Docker Hub Account
https://hub.docker.com

### Step 2: Build and Push Images

**Backend:**
```bash
cd backend
docker build -t yourusername/url-shortener-backend:latest .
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
    # ... rest of config
```

---

## 🌐 Alternative: All-in-One Solutions

### Option A: Render (PostgreSQL + Redis + Backend + Frontend)

**Pros:**
- Everything in one place
- Free PostgreSQL and Redis
- Easy deployment

**Cons:**
- Frontend not optimized (not as fast as Vercel)
- Free tier spins down

### Option B: Railway (All-in-One)

**Pros:**
- Docker Compose support
- Easy setup
- Good for testing

**Cons:**
- Free trial only ($5 credit)
- Then paid

---

## ✅ Recommended Setup (Best Free Tier)

```
Frontend  → Vercel (FREE, always-on, fast CDN)
Backend   → Render (FREE, auto-deploy)
Database  → Supabase (FREE tier)
Redis     → Upstash (FREE tier)
```

**Why this combination:**
- ✅ Vercel optimized for Next.js
- ✅ Render supports Docker easily
- ✅ Supabase has generous free tier
- ✅ Upstash free Redis tier is good
- ✅ All have SSL certificates

---

## 📋 Deployment Checklist

### Pre-Deployment
- [ ] Push code to GitHub
- [ ] Set up Supabase PostgreSQL
- [ ] Set up Upstash Redis
- [ ] Update CORS in backend
- [ ] Update API URLs in frontend
- [ ] Set environment variables

### Backend Deployment
- [ ] Create Render web service
- [ ] Configure Docker
- [ ] Add environment variables
- [ ] Test health endpoint
- [ ] Verify database connection

### Frontend Deployment
- [ ] Create Vercel project
- [ ] Configure build settings
- [ ] Add environment variables
- [ ] Update API URLs
- [ ] Test authentication flow

### Post-Deployment
- [ ] Test URL creation
- [ ] Test redirect functionality
- [ ] Test click tracking
- [ ] Monitor logs
- [ ] Set up custom domains (optional)

---

## 🔐 Environment Variables Summary

### Backend (Render)
```env
DATABASE_URL=postgresql://postgres:xxx@xxx.supabase.co:5432/postgres
REDIS_URL=redis://default:xxx@xxx.upstash.io:6379
SECRET_KEY=generate-random-32-char-string
PORT=8000
PYTHONUNBUFFERED=1
```

### Frontend (Vercel)
```env
NEXT_PUBLIC_API_URL=https://your-backend.onrender.com
```

---

## 🆓 Free Tier Limits

### Render
- 750 hours/month (single instance)
- Spins down after 15 min inactivity
- Auto-wakes on request (first request slow)

### Vercel
- Unlimited deployments
- 100GB bandwidth/month
- Always-on

### Supabase
- 500MB database
- 2GB bandwidth
- Unlimited API requests

### Upstash
- 10,000 commands/day
- 256MB storage
- Global replication

---

## 🚀 Quick Deploy Script

Create `deploy.sh`:

```bash
#!/bin/bash

echo "🚀 Deploying URL Shortener..."

# Push to GitHub
git add .
git commit -m "Deploy to production"
git push origin main

echo "✅ Code pushed to GitHub"
echo "📝 Next steps:"
echo "1. Render will auto-deploy backend"
echo "2. Vercel will auto-deploy frontend"
echo "3. Check deployment status in dashboards"
```

---

## 🐛 Troubleshooting

### Backend not starting
- Check Render logs
- Verify environment variables
- Check database connection string

### Frontend can't connect to backend
- Verify NEXT_PUBLIC_API_URL
- Check CORS settings
- Ensure backend is running

### Database connection failed
- Verify DATABASE_URL format
- Check Supabase connection settings
- Ensure IP whitelist allows Render

### Redis connection failed
- Verify REDIS_URL format
- Check Upstash credentials
- Ensure region matches

---

## 📞 Support Resources

- **Vercel Docs**: https://vercel.com/docs
- **Render Docs**: https://render.com/docs
- **Supabase Docs**: https://supabase.com/docs
- **Upstash Docs**: https://docs.upstash.com

---

**Your app will be live on free tier! 🎉**

