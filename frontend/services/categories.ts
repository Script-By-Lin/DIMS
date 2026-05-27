import api from './api';
import { Category, CategoryFormData } from '@/types';

export const categoriesService = {
  async getAll(): Promise<Category[]> {
    const { data } = await api.get<Category[]>('/categories');
    return data;
  },

  async getById(id: number): Promise<Category> {
    const { data } = await api.get<Category>(`/categories/${id}`);
    return data;
  },

  async create(categoryData: CategoryFormData): Promise<Category> {
    const { data } = await api.post<Category>('/categories', categoryData);
    return data;
  },

  async update(id: number, categoryData: Partial<CategoryFormData>): Promise<Category> {
    const { data } = await api.put<Category>(`/categories/${id}`, categoryData);
    return data;
  },

  async delete(id: number): Promise<void> {
    await api.delete(`/categories/${id}`);
  },
};
