import api from './api';
import { Warehouse, WarehouseFormData } from '@/types';

export const warehousesService = {
  async getAll(): Promise<Warehouse[]> {
    const { data } = await api.get<Warehouse[]>('/warehouses');
    return data;
  },

  async getById(id: number): Promise<Warehouse> {
    const { data } = await api.get<Warehouse>(`/warehouses/${id}`);
    return data;
  },

  async create(warehouseData: WarehouseFormData): Promise<Warehouse> {
    const { data } = await api.post<Warehouse>('/warehouses', warehouseData);
    return data;
  },

  async update(id: number, warehouseData: Partial<WarehouseFormData>): Promise<Warehouse> {
    const { data } = await api.put<Warehouse>(`/warehouses/${id}`, warehouseData);
    return data;
  },

  async delete(id: number): Promise<void> {
    await api.delete(`/warehouses/${id}`);
  },
};
