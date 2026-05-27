'use client';

import { useState, useEffect, useCallback } from 'react';
import { categoriesService } from '@/services/categories';
import { Category, CategoryFormData } from '@/types';

export function useCategories() {
  const [categories, setCategories] = useState<Category[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchCategories = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const data = await categoriesService.getAll();
      setCategories(data);
    } catch (err) {
      setError((err as { message: string }).message || 'Failed to fetch categories');
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchCategories();
  }, [fetchCategories]);

  const createCategory = useCallback(async (data: CategoryFormData) => {
    const category = await categoriesService.create(data);
    await fetchCategories();
    return category;
  }, [fetchCategories]);

  const updateCategory = useCallback(async (id: number, data: Partial<CategoryFormData>) => {
    const category = await categoriesService.update(id, data);
    await fetchCategories();
    return category;
  }, [fetchCategories]);

  const deleteCategory = useCallback(async (id: number) => {
    await categoriesService.delete(id);
    await fetchCategories();
  }, [fetchCategories]);

  return { categories, isLoading, error, createCategory, updateCategory, deleteCategory, refetch: fetchCategories };
}
