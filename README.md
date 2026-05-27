# Inventory Management System

A production-ready full-stack inventory management application built with clean 3-layer architecture.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js, TypeScript, TailwindCSS |
| Backend | Python FastAPI |
| Database | PostgreSQL (Supabase) |
| ORM | SQLAlchemy |
| Auth | JWT (python-jose + bcrypt) |

## Architecture

```
Frontend (Next.js + TypeScript + TailwindCSS)
        │  HTTP / REST
Backend API (FastAPI + Python)
        │
Data Access Layer (SQLAlchemy ORM)
        │
Database (PostgreSQL via Supabase)
```

## Getting Started

### Prerequisites
- Node.js >= 18
- Python >= 3.11
- PostgreSQL or Supabase account

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database URL and secrets
uvicorn main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with API URL
npm run dev
```

### Run Tests
```bash
# Backend
cd backend && pytest

# Frontend
cd frontend && npm test
```

## Project Structure

See `docs/architecture.md` for full details.

## License

MIT
