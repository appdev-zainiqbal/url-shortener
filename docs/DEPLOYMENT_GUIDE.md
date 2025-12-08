# Docker Deployment Guide

## Quick Start - Running the Application

### Prerequisites
- Docker Desktop installed (for macOS/Windows)
- Docker and Docker Compose installed (for Linux)
- At least 4GB RAM available

---

## 🚀 Basic Deployment

### Step 1: Start All Services

```bash
# Navigate to project directory
cd /Users/zain/Public/apps/url-shortener

# Start all containers
docker-compose up
```

This will:
- Build images for backend and frontend
- Start PostgreSQL database
- Start Redis cache
- Start backend API (FastAPI)
- Start frontend (Next.js)

### Step 2: Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379

---

## 🔧 Common Commands

### Start in Background (Detached Mode)
```bash
docker-compose up -d
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres
docker-compose logs -f redis
```

### Stop Services
```bash
# Stop (keeps containers)
docker-compose stop

# Stop and remove containers
docker-compose down

# Stop, remove containers, and volumes (⚠️ deletes data)
docker-compose down -v
```

### Restart Services
```bash
# Restart all
docker-compose restart

# Restart specific service
docker-compose restart backend
docker-compose restart frontend
```

### Rebuild After Code Changes
```bash
# Rebuild and start
docker-compose up --build

# Rebuild specific service
docker-compose up --build backend
```

### Check Status
```bash
docker-compose ps
```

---

## 📦 Production Deployment

### Step 1: Update docker-compose.yml for Production

**Create:** `docker-compose.prod.yml`

```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: url_backend_prod
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000
    # Remove volumes in production (use built image)
    # volumes:
    #   - ./backend:/app
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@postgres:5432/url_db
      - REDIS_URL=redis://redis:6379
      - SECRET_KEY=${SECRET_KEY}
      - NODE_ENV=production
    depends_on:
      - postgres
      - redis
    restart: unless-stopped

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: url_frontend_prod
    # In production, use 'npm start' instead of 'npm run dev'
    command: npm start
    # Remove volumes in production
    # volumes:
    #   - ./frontend:/app
    #   - /app/node_modules
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=production
      - NEXT_PUBLIC_API_URL=http://localhost:8000
    depends_on:
      - backend
    restart: unless-stopped

  postgres:
    image: postgres:18
    container_name: url_postgres_prod
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: url_db
    volumes:
      - postgres_data:/var/lib/postgresql
    # Don't expose port in production (only internal)
    # ports:
    #   - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:8
    container_name: url_redis_prod
    # Don't expose port in production (only internal)
    # ports:
    #   - "6379:6379"
    restart: unless-stopped

volumes:
  postgres_data:
```

### Step 2: Create Environment File

**Create:** `.env.production`

```bash
# Database
POSTGRES_PASSWORD=your_secure_password_here

# Backend
SECRET_KEY=your_super_secret_jwt_key_here

# Frontend
NEXT_PUBLIC_API_URL=http://your-domain.com:8000
```

### Step 3: Build Production Images

```bash
# Build production images
docker-compose -f docker-compose.prod.yml build

# Start production services
docker-compose -f docker-compose.prod.yml up -d
```

---

## 🌐 Deployment Options

### Option 1: Local Server / VPS

1. **SSH into your server**
   ```bash
   ssh user@your-server.com
   ```

2. **Clone repository**
   ```bash
   git clone your-repo-url
   cd url-shortener
   ```

3. **Install Docker**
   ```bash
   # Ubuntu/Debian
   curl -fsSL https://get.docker.com -o get-docker.sh
   sh get-docker.sh
   
   # Install docker-compose
   sudo apt-get install docker-compose-plugin
   ```

4. **Start services**
   ```bash
   docker-compose up -d --build
   ```

5. **Set up reverse proxy (Nginx)**
   ```nginx
   # /etc/nginx/sites-available/url-shortener
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://localhost:3000;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
           proxy_cache_bypass $http_upgrade;
       }

       location /api {
           rewrite ^/api/(.*) /$1 break;
           proxy_pass http://localhost:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

---

### Option 2: Cloud Platforms

#### AWS / DigitalOcean / Linode

1. Create a VPS (Ubuntu 22.04 recommended)
2. Install Docker and Docker Compose
3. Clone repository
4. Run `docker-compose up -d`
5. Configure firewall to allow ports 80, 443, 3000, 8000

#### Heroku (Alternative)

```bash
# Install Heroku CLI
heroku login

# Create app
heroku create url-shortener

# Add PostgreSQL and Redis addons
heroku addons:create heroku-postgresql:mini
heroku addons:create heroku-redis:mini

# Deploy
git push heroku main
```

---

### Option 3: Docker Swarm (Multi-server)

```bash
# Initialize swarm
docker swarm init

# Deploy stack
docker stack deploy -c docker-compose.prod.yml url-shortener

# Check status
docker service ls
```

---

### Option 4: Kubernetes (K8s)

Create Kubernetes manifests:

**backend-deployment.yaml:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: backend
spec:
  replicas: 2
  selector:
    matchLabels:
      app: backend
  template:
    metadata:
      labels:
        app: backend
    spec:
      containers:
      - name: backend
        image: your-registry/url-shortener-backend:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: db-secret
              key: url
```

---

## 🔒 Security Considerations

### 1. Environment Variables

**Never commit secrets!** Use environment variables:

```bash
# .env (add to .gitignore)
POSTGRES_PASSWORD=secure_password_123
SECRET_KEY=your_jwt_secret_key_here
REDIS_PASSWORD=redis_password_123
```

### 2. Database Security

```yaml
# In docker-compose.yml
postgres:
  environment:
    POSTGRES_PASSWORD_FILE: /run/secrets/postgres_password
  secrets:
    - postgres_password

secrets:
  postgres_password:
    file: ./secrets/postgres_password.txt
```

### 3. Network Security

- Don't expose database/Redis ports publicly
- Use reverse proxy (Nginx) with SSL
- Enable firewall (ufw, iptables)
- Use strong passwords

### 4. CORS Configuration

**For production, update CORS in backend:**

```python
# backend/app/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-domain.com"],  # Specific domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
```

---

## 📊 Monitoring & Maintenance

### Health Checks

Add to docker-compose.yml:

```yaml
services:
  backend:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

### Backup Database

```bash
# Backup
docker-compose exec postgres pg_dump -U postgres url_db > backup.sql

# Restore
docker-compose exec -T postgres psql -U postgres url_db < backup.sql
```

### View Container Stats

```bash
docker stats
```

### Clean Up

```bash
# Remove unused images
docker image prune

# Remove unused volumes
docker volume prune

# Remove everything unused
docker system prune -a
```

---

## 🐛 Troubleshooting

### Container won't start
```bash
# Check logs
docker-compose logs [service-name]

# Check container status
docker-compose ps
```

### Database connection error
```bash
# Check if postgres is running
docker-compose ps postgres

# Restart postgres
docker-compose restart postgres
```

### Port already in use
```bash
# Find process using port
lsof -i :3000
lsof -i :8000

# Kill process or change port in docker-compose.yml
```

### Rebuild after code changes
```bash
# Force rebuild
docker-compose up --build --force-recreate
```

---

## 📝 Quick Reference

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Rebuild
docker-compose up --build -d

# Restart
docker-compose restart

# Check status
docker-compose ps

# Access container shell
docker-compose exec backend bash
docker-compose exec frontend sh

# Database commands
docker-compose exec postgres psql -U postgres -d url_db

# Redis commands
docker-compose exec redis redis-cli
```

---

## 🎯 Production Checklist

- [ ] Set strong passwords in environment variables
- [ ] Configure CORS for your domain
- [ ] Set up SSL/HTTPS (Let's Encrypt)
- [ ] Configure reverse proxy (Nginx)
- [ ] Set up database backups
- [ ] Configure monitoring/alerting
- [ ] Set resource limits in docker-compose
- [ ] Use production Dockerfiles (multi-stage builds)
- [ ] Remove development volumes
- [ ] Set up log rotation
- [ ] Configure firewall rules
- [ ] Test disaster recovery

---

## 🚀 One-Command Deployment

Create `deploy.sh`:

```bash
#!/bin/bash
set -e

echo "🚀 Starting deployment..."

# Pull latest code
git pull origin main

# Build and start
docker-compose -f docker-compose.prod.yml up -d --build

# Wait for services
sleep 10

# Check health
curl -f http://localhost:8000/health || exit 1

echo "✅ Deployment complete!"
```

Make executable:
```bash
chmod +x deploy.sh
./deploy.sh
```

---

That's it! Your URL shortener is now ready to deploy! 🎉

