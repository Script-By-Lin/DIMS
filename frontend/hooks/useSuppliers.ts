'use client';

import { useState, useEffect, useCallback } from 'react';
import { suppliersService } from '@/services/suppliers';
import { Supplier, SupplierFormData } from '@/types';

export function useSuppliers() {
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchSuppliers = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const data = await suppliersService.getAll();
      setSuppliers(data);
    } catch (err) {
      setError((err as { message: string }).message || 'Failed to fetch suppliers');
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchSuppliers();
  }, [fetchSuppliers]);

  const createSupplier = useCallback(async (data: SupplierFormData) => {
    const supplier = await suppliersService.create(data);
    await fetchSuppliers();
    return supplier;
  }, [fetchSuppliers]);

  const updateSupplier = useCallback(async (id: number, data: Partial<SupplierFormData>) => {
    const supplier = await suppliersService.update(id, data);
    await fetchSuppliers();
    return supplier;
  }, [fetchSuppliers]);

  const deleteSupplier = useCallback(async (id: number) => {
    await suppliersService.delete(id);
    await fetchSuppliers();
  }, [fetchSuppliers]);

  return { suppliers, isLoading, error, createSupplier, updateSupplier, deleteSupplier, refetch: fetchSuppliers };
}
