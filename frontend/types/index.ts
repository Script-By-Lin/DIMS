// Auth Types
export interface User {
  id: number;
  email: string;
  full_name: string;
  is_active: boolean;
  created_at: string;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  email: string;
  password: string;
  full_name: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

// Product Types
export interface Product {
  id: number;
  name: string;
  sku: string;
  description: string;
  price: number;
  quantity: number;
  min_stock_level: number;
  category_id: number;
  category?: Category;
  supplier_id: number;
  supplier?: Supplier;
  warehouse_id: number;
  warehouse?: Warehouse;
  status: 'in_stock' | 'low_stock' | 'out_of_stock';
  created_at: string;
  updated_at: string;
}

export interface ProductFormData {
  name: string;
  sku: string;
  description: string;
  price: number;
  quantity: number;
  min_stock_level: number;
  category_id: number;
  supplier_id: number;
  warehouse_id: number;
}

// Category Types
export interface Category {
  id: number;
  name: string;
  description: string;
  product_count?: number;
  created_at: string;
  updated_at: string;
}

export interface CategoryFormData {
  name: string;
  description: string;
}

// Supplier Types
export interface Supplier {
  id: number;
  name: string;
  email: string;
  phone: string;
  address: string;
  contact_person: string;
  created_at: string;
  updated_at: string;
}

export interface SupplierFormData {
  name: string;
  email: string;
  phone: string;
  address: string;
  contact_person: string;
}

// Warehouse Types
export interface Warehouse {
  id: number;
  name: string;
  location: string;
  capacity: number;
  current_stock: number;
  manager: string;
  created_at: string;
  updated_at: string;
}

export interface WarehouseFormData {
  name: string;
  location: string;
  capacity: number;
  manager: string;
}

// Stock Movement Types
export interface StockMovement {
  id: number;
  product_id: number;
  product?: Product;
  warehouse_id: number;
  warehouse?: Warehouse;
  movement_type: 'IN' | 'OUT';
  quantity: number;
  reference: string;
  notes: string;
  created_at: string;
}

export interface StockMovementFormData {
  product_id: number;
  warehouse_id: number;
  movement_type: 'IN' | 'OUT';
  quantity: number;
  reference: string;
  notes: string;
}

// Dashboard Types
export interface DashboardStats {
  total_products: number;
  low_stock_count: number;
  total_categories: number;
  recent_movements_count: number;
  total_value: number;
  products_change: number;
  low_stock_change: number;
  categories_change: number;
  movements_change: number;
}

// API Types
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  per_page: number;
  total_pages: number;
}

export interface ApiError {
  message: string;
  detail?: string;
  status_code: number;
}

export interface QueryParams {
  page?: number;
  per_page?: number;
  search?: string;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
  [key: string]: string | number | undefined;
}
