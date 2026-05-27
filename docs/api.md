# API Documentation

## Base URL

```
http://localhost:8000/api
```

## Authentication

All protected endpoints require a JWT token in the Authorization header:

```
Authorization: Bearer <token>
```

## Standard Response Format

### Success
```json
{
  "success": true,
  "data": { ... },
  "error": null
}
```

### Error
```json
{
  "success": false,
  "data": null,
  "error": "Error message description"
}
```

### Paginated
```json
{
  "success": true,
  "data": [ ... ],
  "total": 100,
  "page": 1,
  "page_size": 20,
  "error": null
}
```

---

## Endpoints

### Auth

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/auth/register` | Register new user | No |
| POST | `/api/auth/login` | Login and get JWT | No |
| POST | `/api/auth/refresh` | Refresh JWT token | Yes |

#### POST /api/auth/register
```json
// Request
{
  "email": "user@example.com",
  "password": "securepassword",
  "full_name": "John Doe"
}

// Response
{
  "success": true,
  "data": {
    "id": "uuid",
    "email": "user@example.com",
    "full_name": "John Doe",
    "role": "staff"
  }
}
```

#### POST /api/auth/login
```json
// Request
{
  "email": "user@example.com",
  "password": "securepassword"
}

// Response
{
  "success": true,
  "data": {
    "access_token": "eyJ...",
    "token_type": "bearer",
    "expires_in": 1800
  }
}
```

---

### Users

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/users` | List all users | Yes (Admin) |
| GET | `/api/users/{id}` | Get user by ID | Yes |
| PUT | `/api/users/{id}` | Update user | Yes |
| DELETE | `/api/users/{id}` | Delete user | Yes (Admin) |

---

### Products

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/products` | List products (paginated) | Yes |
| GET | `/api/products/{id}` | Get product by ID | Yes |
| POST | `/api/products` | Create product | Yes |
| PUT | `/api/products/{id}` | Update product | Yes |
| DELETE | `/api/products/{id}` | Delete product | Yes (Admin/Manager) |

#### Query Parameters (GET /api/products)
- `page` (int, default: 1)
- `page_size` (int, default: 20)
- `search` (string) — search by name or SKU
- `category_id` (uuid) — filter by category
- `supplier_id` (uuid) — filter by supplier
- `low_stock` (bool) — only show low stock items

#### POST /api/products
```json
{
  "sku": "PRD-001",
  "name": "Widget A",
  "description": "High quality widget",
  "category_id": "uuid",
  "supplier_id": "uuid",
  "unit_price": 29.99,
  "quantity": 100,
  "reorder_level": 10
}
```

---

### Categories

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/categories` | List categories | Yes |
| GET | `/api/categories/{id}` | Get category | Yes |
| POST | `/api/categories` | Create category | Yes |
| PUT | `/api/categories/{id}` | Update category | Yes |
| DELETE | `/api/categories/{id}` | Delete category | Yes (Admin/Manager) |

---

### Suppliers

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/suppliers` | List suppliers | Yes |
| GET | `/api/suppliers/{id}` | Get supplier | Yes |
| POST | `/api/suppliers` | Create supplier | Yes |
| PUT | `/api/suppliers/{id}` | Update supplier | Yes |
| DELETE | `/api/suppliers/{id}` | Delete supplier | Yes (Admin/Manager) |

---

### Warehouses

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/warehouses` | List warehouses | Yes |
| GET | `/api/warehouses/{id}` | Get warehouse | Yes |
| POST | `/api/warehouses` | Create warehouse | Yes |
| PUT | `/api/warehouses/{id}` | Update warehouse | Yes |
| DELETE | `/api/warehouses/{id}` | Delete warehouse | Yes (Admin/Manager) |

---

### Stock Movements

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/stock-movements` | List movements (paginated) | Yes |
| GET | `/api/stock-movements/{id}` | Get movement | Yes |
| POST | `/api/stock-movements` | Create movement | Yes |

#### Query Parameters (GET /api/stock-movements)
- `page`, `page_size`
- `product_id` (uuid)
- `warehouse_id` (uuid)
- `movement_type` (IN/OUT)
- `start_date`, `end_date` (ISO format)

#### POST /api/stock-movements
```json
{
  "product_id": "uuid",
  "warehouse_id": "uuid",
  "movement_type": "IN",
  "quantity": 50,
  "reference": "PO-2024-001",
  "notes": "Received from supplier"
}
```

---

### Dashboard

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/dashboard/stats` | Get dashboard statistics | Yes |
| GET | `/api/dashboard/low-stock` | Get low stock alerts | Yes |
| GET | `/api/dashboard/recent-movements` | Get recent movements | Yes |

#### GET /api/dashboard/stats Response
```json
{
  "success": true,
  "data": {
    "total_products": 150,
    "total_categories": 12,
    "total_suppliers": 8,
    "total_warehouses": 3,
    "low_stock_count": 5,
    "total_stock_value": 125000.00,
    "movements_today": 12
  }
}
```
