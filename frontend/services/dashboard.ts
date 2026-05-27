import api from './api';
import { DashboardStats, Product, StockMovement } from '@/types';

export const dashboardService = {
  async getStats(): Promise<DashboardStats> {
    const { data } = await api.get<DashboardStats>('/dashboard/stats');
    return data;
  },

  async getLowStock(): Promise<Product[]> {
    const { data } = await api.get<Product[]>('/dashboard/low-stock');
    return data;
  },

  async getRecentMovements(): Promise<StockMovement[]> {
    const { data } = await api.get<StockMovement[]>('/dashboard/recent-movements');
    return data;
  },
};
