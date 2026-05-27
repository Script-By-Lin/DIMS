'use client';

import { useState, useEffect, useCallback } from 'react';
import { stockMovementsService } from '@/services/stockMovements';
import { StockMovement, StockMovementFormData, PaginatedResponse, QueryParams } from '@/types';

export function useStockMovements(initialParams?: QueryParams) {
  const [movements, setMovements] = useState<StockMovement[]>([]);
  const [pagination, setPagination] = useState({ total: 0, page: 1, per_page: 10, total_pages: 0 });
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [params, setParams] = useState<QueryParams>(initialParams || { page: 1, per_page: 10 });

  const fetchMovements = useCallback(async (queryParams?: QueryParams) => {
    setIsLoading(true);
    setError(null);
    try {
      const response: PaginatedResponse<StockMovement> = await stockMovementsService.getAll(queryParams || params);
      setMovements(response.items);
      setPagination({
        total: response.total,
        page: response.page,
        per_page: response.per_page,
        total_pages: response.total_pages,
      });
    } catch (err) {
      setError((err as { message: string }).message || 'Failed to fetch stock movements');
    } finally {
      setIsLoading(false);
    }
  }, [params]);

  useEffect(() => {
    fetchMovements();
  }, [fetchMovements]);

  const createMovement = useCallback(async (data: StockMovementFormData) => {
    const movement = await stockMovementsService.create(data);
    await fetchMovements();
    return movement;
  }, [fetchMovements]);

  return { movements, pagination, isLoading, error, params, setParams, createMovement, refetch: fetchMovements };
}
