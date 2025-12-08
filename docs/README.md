# URL Shortener SaaS

A full-stack URL shortener application built with FastAPI, Next.js, PostgreSQL, and Redis.

## 🚀 Quick Start

### Prerequisites
- Docker Desktop (macOS/Windows) or Docker + Docker Compose (Linux)
- 4GB+ RAM available

### Start the Application

```bash
# Option 1: Interactive start
docker-compose up

# Option 2: Background start
docker-compose up -d

# Option 3: Use quick start script
./QUICK_START.sh
```

### Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 📋 Features

- ✅ User authentication (JWT)
- ✅ URL shortening with auto-generated or custom codes
- ✅ Real-time click tracking (Redis)
- ✅ Redis caching for fast redirects
- ✅ QR code generation
- ✅ Copy to clipboard
- ✅ Analytics dashboard with charts
- ✅ Auto-refreshing click counts
- ✅ Responsive design

## 🏗️ Architecture

```
┌─────────────┐
│   Frontend  │  Next.js 14, TypeScript, Tailwind CSS
│  (Port 3000)│
└──────┬──────┘
       │
       │ HTTP/HTTPS
       │
┌──────▼──────┐
│   Backend   │  FastAPI, Python 3.11
│  (Port 8000)│
└──┬───────┬──┘
   │       │
   │       │
┌──▼──┐ ┌─▼────┐
│Postgres│ │ Redis │
│ :5432 │ │ :6379 │
└───────┘ └───────┘
```

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database
- **PostgreSQL** - Relational database
- **Redis** - Caching and real-time click tracking
- **JWT** - Authentication

### Frontend
- **Next.js 14** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **Recharts** - Data visualization

## 📁 Project Structure

```
url-shortener/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI app & routes
│   │   ├── models.py        # Database models
│   │   ├── schemas.py       # Pydantic schemas
│   │   ├── crud.py          # Database operations
│   │   ├── auth.py          # JWT & password hashing
│   │   ├── database.py      # DB connection
│   │   ├── redis_client.py  # Redis operations
│   │   └── utils.py         # Utility functions
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── app/
│   │   ├── dashboard/       # Dashboard page
│   │   ├── auth/            # Login/Register pages
│   │   ├── components/      # React components
│   │   └── layout.tsx
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 🔧 Development

### Start Development Environment

```bash
docker-compose up
```

This starts all services with hot-reload enabled.

### Stop Services

```bash
docker-compose down
```

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Rebuild After Changes

```bash
docker-compose up --build
```

## 📡 API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token

### URLs (Require Authentication)
- `POST /urls/` - Create short URL
- `GET /urls` - Get all user URLs
- `GET /urls/{short_code}` - Redirect to original URL

### Public
- `GET /` - Health check
- `GET /health` - Detailed health status

See [API_ENDPOINTS.md](./API_ENDPOINTS.md) for detailed API documentation.

## 🔐 Environment Variables

Create `.env` file (optional):

```env
# Database
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=url_db

# Backend
SECRET_KEY=your_secret_key_here
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/url_db
REDIS_URL=redis://redis:6379

# Frontend
NODE_ENV=development
```

## 🧪 Testing

### Test API with curl

```bash
# Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123"}'

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123"}'

# Create URL (replace YOUR_TOKEN)
curl -X POST http://localhost:8000/urls/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"original_url":"https://google.com"}'
```

## 📊 Database Access

### Connect to PostgreSQL

```bash
docker-compose exec postgres psql -U postgres -d url_db
```

### Connect to Redis

```bash
docker-compose exec redis redis-cli
```

## 🚢 Deployment

See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for:
- Production deployment
- Cloud platform setup
- Security considerations
- Monitoring & backups

## 🐛 Troubleshooting

### Port already in use
```bash
# Find process using port
lsof -i :3000
lsof -i :8000

# Kill process or change ports in docker-compose.yml
```

### Container won't start
```bash
# Check logs
docker-compose logs [service-name]

# Rebuild
docker-compose up --build
```

### Database connection error
```bash
# Restart postgres
docker-compose restart postgres

# Check if running
docker-compose ps postgres
```

## 📝 License

MIT

## 👤 Author

Built as part of a 6-hour crash project to demonstrate full-stack development skills.

## 🙏 Acknowledgments

- FastAPI documentation
- Next.js documentation
- Docker documentation

