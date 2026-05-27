# Inventory Management — To-Do List

## Architecture & Design
- [x] Design 3-layer architecture (Presentation → Business Logic → Data Access)
- [x] Define technology stack (Next.js, FastAPI, PostgreSQL/Supabase, SQLAlchemy)
- [x] Plan directory structure per GEMINI.md specifications
- [x] Create implementation plan

## Build Phases
1. [ ] Scaffold project directories
2. [ ] Initialize Next.js frontend
3. [ ] Initialize FastAPI backend
4. [ ] Create database models (User, Product, Category, Supplier, Warehouse, StockMovement)
5. [ ] Implement repositories (data access layer)
6. [ ] Implement business services
7. [ ] Implement API routes and controllers
8. [ ] Implement MCP generic integration
9. [ ] Scaffold external API integrations
10. [ ] Build frontend pages and components
11. [ ] Add middleware (auth, logging, rate limiting)
12. [ ] Write tests
13. [ ] Write documentation

## Key Decisions (Defaults)
- Database: Supabase PostgreSQL
- Auth: Built-in JWT via FastAPI
- MCP: Generic scaffold only
- External APIs: Stub all (email, storage, AI, payment)
- TailwindCSS: v4
