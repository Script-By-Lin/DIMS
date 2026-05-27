'use client';

import { useState, useEffect, useCallback } from 'react';
import { productsService } from '@/services/products';
import { Product, ProductFormData, PaginatedResponse, QueryParams } from '@/types';

export function useProducts(initialParams?: QueryParams) {
  const [products, setProducts] = useState<Product[]>([]);
  const [pagination, setPagination] = useState({ total: 0, page: 1, per_page: 10, total_pages: 0 });
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [params, setParams] = useState<QueryParams>(initialParams || { page: 1, per_page: 10 });

  const fetchProducts = useCallback(async (queryParams?: QueryParams) => {
    setIsLoading(true);
    setError(null);
    try {
      const response: PaginatedResponse<Product> = await productsService.getAll(queryParams || params);
      setProducts(response.items);
      setPagination({
        total: response.total,
        page: response.page,
        per_page: response.per_page,
        total_pages: response.total_pages,
      });
    } catch (err) {
      setError((err as { message: string }).message || 'Failed to fetch products');
    } finally {
      setIsLoading(false);
    }
  }, [params]);

  useEffect(() => {
    fetchProducts();
  }, [fetchProducts]);

  const createProduct = useCallback(async (data: ProductFormData) => {
    try {
      const product = await productsService.create(data);
      await fetchProducts();
      return product;
    } catch (err) {
      throw err;
    }
  }, [fetchProducts]);

  const updateProduct = useCallback(async (id: number, data: Partial<ProductFormData>) => {
    try {
      const product = await productsService.update(id, data);
      await fetchProducts();
      return product;
    } catch (err) {
      throw err;
    }
  }, [fetchProducts]);

  const deleteProduct = useCallback(async (id: number) => {
    try {
      await productsService.delete(id);
      await fetchProducts();
    } catch (err) {
      throw err;
    }
  }, [fetchProducts]);

  return {
    products,
    pagination,
    isLoading,
    error,
    params,
    setParams,
    fetchProducts,
    createProduct,
    updateProduct,
    deleteProduct,
    refetch: fetchProducts,
  };
}
