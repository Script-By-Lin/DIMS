import api from './api';
import { Supplier, SupplierFormData } from '@/types';

export const suppliersService = {
  async getAll(): Promise<Supplier[]> {
    const { data } = await api.get<Supplier[]>('/suppliers');
    return data;
  },

  async getById(id: number): Promise<Supplier> {
    const { data } = await api.get<Supplier>(`/suppliers/${id}`);
    return data;
  },

  async create(supplierData: SupplierFormData): Promise<Supplier> {
    const { data } = await api.post<Supplier>('/suppliers', supplierData);
    return data;
  },

  async update(id: number, supplierData: Partial<SupplierFormData>): Promise<Supplier> {
    const { data } = await api.put<Supplier>(`/suppliers/${id}`, supplierData);
    return data;
  },

  async delete(id: number): Promise<void> {
    await api.delete(`/suppliers/${id}`);
  },
};
