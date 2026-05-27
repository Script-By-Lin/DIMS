'use client';

import { useState, useEffect, useCallback } from 'react';
import { warehousesService } from '@/services/warehouses';
import { Warehouse, WarehouseFormData } from '@/types';

export function useWarehouses() {
  const [warehouses, setWarehouses] = useState<Warehouse[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchWarehouses = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const data = await warehousesService.getAll();
      setWarehouses(data);
    } catch (err) {
      setError((err as { message: string }).message || 'Failed to fetch warehouses');
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchWarehouses();
  }, [fetchWarehouses]);

  const createWarehouse = useCallback(async (data: WarehouseFormData) => {
    const warehouse = await warehousesService.create(data);
    await fetchWarehouses();
    return warehouse;
  }, [fetchWarehouses]);

  const updateWarehouse = useCallback(async (id: number, data: Partial<WarehouseFormData>) => {
    const warehouse = await warehousesService.update(id, data);
    await fetchWarehouses();
    return warehouse;
  }, [fetchWarehouses]);

  const deleteWarehouse = useCallback(async (id: number) => {
    await warehousesService.delete(id);
    await fetchWarehouses();
  }, [fetchWarehouses]);

  return { warehouses, isLoading, error, createWarehouse, updateWarehouse, deleteWarehouse, refetch: fetchWarehouses };
}
