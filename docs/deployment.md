# Deployment Guide

## Deployment Options

### Option 1: Docker (Recommended)

#### Prerequisites
- Docker >= 24.x
- Docker Compose >= 2.x

#### docker-compose.yml

```yaml
version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - db
    restart: unless-stopped

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    env_file:
      - ./frontend/.env.local
    depends_on:
      - backend
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: inventory_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped

volumes:
  postgres_data:
```

#### Backend Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### Frontend Dockerfile

```dockerfile
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM node:20-alpine AS runner

WORKDIR /app

COPY --from=builder /app/.next/standalone ./
COPY --from=builder /app/.next/static ./.next/static
COPY --from=builder /app/public ./public

EXPOSE 3000

CMD ["node", "server.js"]
```

#### Deploy

```bash
docker-compose up -d --build
```

---

### Option 2: Vercel (Frontend) + Railway (Backend)

#### Frontend on Vercel
1. Push frontend/ to a Git repository
2. Connect to Vercel
3. Set environment variables in Vercel dashboard
4. Deploy automatically on push

#### Backend on Railway
1. Push backend/ to a Git repository
2. Connect to Railway
3. Add PostgreSQL plugin
4. Set environment variables
5. Deploy

---

### Option 3: Traditional VPS

#### Setup
1. Provision a Linux VPS (Ubuntu 22.04+)
2. Install Nginx, Python 3.11+, Node.js 18+, PostgreSQL
3. Clone repository
4. Setup backend with Gunicorn + Uvicorn workers
5. Build frontend with `npm run build`
6. Configure Nginx reverse proxy

#### Nginx Configuration
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    # Frontend
    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Production Checklist

- [ ] Set `APP_ENV=production`
- [ ] Set `APP_DEBUG=false`
- [ ] Use strong `JWT_SECRET` (min 32 chars)
- [ ] Configure proper CORS origins
- [ ] Enable HTTPS (SSL/TLS)
- [ ] Set up database backups
- [ ] Configure logging (centralized)
- [ ] Set up monitoring/alerting
- [ ] Rate limiting configured
- [ ] Environment variables secured
