import api from './api';
import { Product, ProductFormData, PaginatedResponse, QueryParams } from '@/types';

export const productsService = {
  async getAll(params?: QueryParams): Promise<PaginatedResponse<Product>> {
    const { data } = await api.get<PaginatedResponse<Product>>('/products', { params });
    return data;
  },

  async getById(id: number): Promise<Product> {
    const { data } = await api.get<Product>(`/products/${id}`);
    return data;
  },

  async create(productData: ProductFormData): Promise<Product> {
    const { data } = await api.post<Product>('/products', productData);
    return data;
  },

  async update(id: number, productData: Partial<ProductFormData>): Promise<Product> {
    const { data } = await api.put<Product>(`/products/${id}`, productData);
    return data;
  },

  async delete(id: number): Promise<void> {
    await api.delete(`/products/${id}`);
  },
};
