# Architecture Overview

## System Architecture

The Inventory Management System follows a **clean 3-layer architecture** with strict separation of concerns.

```
┌─────────────────────────────────────────────────────┐
│                    Frontend                          │
│              Next.js + TypeScript                    │
│              TailwindCSS + App Router                │
│                                                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │  Pages   │  │Components│  │ Services │          │
│  │ (Views)  │──│  (UI)    │  │(API Calls)│          │
│  └──────────┘  └──────────┘  └──────────┘          │
│        │              │             │                │
│        └──────────────┴─────────────┘                │
│                       │                              │
└───────────────────────┼──────────────────────────────┘
                        │ HTTP / REST
┌───────────────────────┼──────────────────────────────┐
│                  Backend API                         │
│                 Python FastAPI                       │
│                                                     │
│  ┌─────────────────────────────────────────────┐    │
│  │          API Layer (Routes + Controllers)     │    │
│  │  - Route definitions                         │    │
│  │  - Request/response handling                 │    │
│  │  - Input validation (Pydantic schemas)       │    │
│  └─────────────────┬───────────────────────────┘    │
│                    │                                 │
│  ┌─────────────────┴───────────────────────────┐    │
│  │          Business Logic Layer (Services)      │    │
│  │  - Core application logic                    │    │
│  │  - Workflow processing                       │    │
│  │  - Validation rules                          │    │
│  └─────────────────┬───────────────────────────┘    │
│                    │                                 │
│  ┌─────────────────┴───────────────────────────┐    │
│  │       Data Access Layer (Repositories)        │    │
│  │  - Database queries (SQLAlchemy)             │    │
│  │  - CRUD operations                           │    │
│  │  - Custom queries                            │    │
│  └─────────────────┬───────────────────────────┘    │
│                    │                                 │
│  ┌─────────────────┴───────────────────────────┐    │
│  │              Models (ORM)                     │    │
│  │  - SQLAlchemy table definitions              │    │
│  │  - Relationships                             │    │
│  └─────────────────────────────────────────────┘    │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐                │
│  │     MCP      │  │ Integrations │                │
│  │  (Generic)   │  │ (External)   │                │
│  └──────────────┘  └──────────────┘                │
│                                                     │
└───────────────────────┼──────────────────────────────┘
                        │
┌───────────────────────┼──────────────────────────────┐
│                  Database                            │
│          PostgreSQL (via Supabase)                   │
└──────────────────────────────────────────────────────┘
```

## Directory Structure

```
Inventory_Management/
├── frontend/                    # Presentation Layer
│   ├── app/                     # Next.js App Router
│   ├── components/              # Reusable UI components
│   ├── services/                # API client services
│   ├── hooks/                   # Custom React hooks
│   ├── utils/                   # Utilities
│   └── styles/                  # Global styles
│
├── backend/                     # Business + Data Layers
│   ├── api/                     # API Layer
│   │   ├── routes/              # Route definitions
│   │   └── controllers/         # Request handlers
│   ├── services/                # Business Logic Layer
│   │   ├── business/            # Core services
│   │   └── mcp/                 # MCP integration
│   ├── repositories/            # Data Access Layer
│   ├── models/                  # ORM Models
│   ├── schemas/                 # Pydantic schemas
│   ├── integrations/            # External APIs
│   ├── middleware/              # Cross-cutting concerns
│   ├── core/                    # Config & security
│   └── database/               # Migrations & seeds
│
├── shared/                      # Shared types & constants
├── tests/                       # Test suites
├── docs/                        # Documentation
└── scripts/                     # Utility scripts
```

## Data Flow

### Request Lifecycle

```
Client Request
    → Route (URL matching)
    → Middleware (auth, logging, rate limiting)
    → Controller (request parsing, response formatting)
    → Service (business logic, validation)
    → Repository (database query)
    → Database
    → Response (reverse path)
```

### Authentication Flow

```
1. User registers → POST /api/auth/register
2. User logs in → POST /api/auth/login → JWT token returned
3. Subsequent requests include JWT in Authorization header
4. Middleware validates token and injects user context
5. Protected routes check user role for authorization
```

## Data Model

```
┌──────────┐     ┌──────────┐     ┌──────────┐
│   User   │     │ Category │     │ Supplier │
│──────────│     │──────────│     │──────────│
│ id       │     │ id       │     │ id       │
│ email    │     │ name     │     │ name     │
│ role     │     │ desc     │     │ email    │
└──────────┘     └────┬─────┘     └────┬─────┘
     │                │                │
     │           ┌────┴────────────────┘
     │           │
     │      ┌────┴─────┐     ┌───────────┐
     │      │ Product  │     │ Warehouse │
     │      │──────────│     │───────────│
     │      │ id       │     │ id        │
     │      │ sku      │     │ name      │
     │      │ name     │     │ location  │
     │      │ quantity │     │ capacity  │
     │      └────┬─────┘     └─────┬─────┘
     │           │                 │
     │      ┌────┴─────────────────┘
     │      │
     │ ┌────┴──────────┐
     └─┤StockMovement  │
       │───────────────│
       │ id            │
       │ movement_type │
       │ quantity      │
       │ reference     │
       └───────────────┘
```

## Key Design Decisions

1. **Async Throughout**: All database operations and HTTP calls use async/await
2. **Repository Pattern**: Database access is abstracted behind repositories
3. **Service Layer**: All business logic is centralized in services
4. **Thin Controllers**: Controllers only handle request/response formatting
5. **Generic MCP**: MCP integration is pluggable and configurable
6. **JWT Auth**: Stateless authentication with role-based access control
7. **Structured Logging**: JSON-formatted logs for all operations
