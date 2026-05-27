import api from './api';
import { StockMovement, StockMovementFormData, PaginatedResponse, QueryParams } from '@/types';

export const stockMovementsService = {
  async getAll(params?: QueryParams): Promise<PaginatedResponse<StockMovement>> {
    const { data } = await api.get<PaginatedResponse<StockMovement>>('/stock-movements', { params });
    return data;
  },

  async getById(id: number): Promise<StockMovement> {
    const { data } = await api.get<StockMovement>(`/stock-movements/${id}`);
    return data;
  },

  async create(movementData: StockMovementFormData): Promise<StockMovement> {
    const { data } = await api.post<StockMovement>('/stock-movements', movementData);
    return data;
  },
};
