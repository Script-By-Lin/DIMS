# Environment Setup Guide

## Prerequisites

- **Node.js** >= 18.x ([Download](https://nodejs.org/))
- **Python** >= 3.11 ([Download](https://python.org/))
- **PostgreSQL** >= 14 or a Supabase account ([Supabase](https://supabase.com/))
- **Git** ([Download](https://git-scm.com/))

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Inventory_Management
```

### 2. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp ../.env.example .env

# Edit .env with your configuration
# Required: DATABASE_URL, JWT_SECRET
```

### 3. Database Setup

#### Option A: Supabase (Recommended)
1. Create a project at [supabase.com](https://supabase.com/)
2. Go to Settings → Database → Connection string
3. Copy the URI and set it as `DATABASE_URL` in `.env`
4. Format: `postgresql+asyncpg://user:password@host:5432/postgres`

#### Option B: Local PostgreSQL
1. Install PostgreSQL
2. Create a database: `createdb inventory_db`
3. Set `DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/inventory_db`

#### Initialize Database
```bash
# Run from project root
python scripts/init_db.py

# Seed sample data (optional)
python -m backend.database.seed.seed_data
```

### 4. Start Backend Server

```bash
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000/api
- Swagger Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 5. Frontend Setup

```bash
# Navigate to frontend (from project root)
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env.local

# Edit .env.local
# Set NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

### 6. Start Frontend Dev Server

```bash
cd frontend
npm run dev
```

The frontend will be available at http://localhost:3000

## Environment Variables

### Backend (.env)

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| DATABASE_URL | PostgreSQL connection string | Yes | - |
| JWT_SECRET | Secret key for JWT tokens | Yes | - |
| JWT_ALGORITHM | JWT algorithm | No | HS256 |
| JWT_EXPIRATION_MINUTES | Token expiry | No | 30 |
| MCP_SERVER_URL | MCP server URL | No | - |
| MCP_API_KEY | MCP API key | No | - |
| MCP_TIMEOUT | MCP request timeout | No | 30 |
| APP_NAME | Application name | No | Inventory Management |
| APP_ENV | Environment | No | development |
| APP_DEBUG | Debug mode | No | true |
| CORS_ORIGINS | Allowed CORS origins | No | http://localhost:3000 |

### Frontend (.env.local)

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| NEXT_PUBLIC_API_URL | Backend API base URL | Yes | http://localhost:8000/api |

## Troubleshooting

### Common Issues

**Database connection failed**
- Ensure PostgreSQL is running
- Check DATABASE_URL format
- Verify credentials

**JWT errors**
- Ensure JWT_SECRET is set
- Check token expiration

**CORS errors**
- Ensure CORS_ORIGINS includes frontend URL
- Check that backend is running

**Frontend can't reach backend**
- Ensure backend is running on port 8000
- Check NEXT_PUBLIC_API_URL in .env.local
