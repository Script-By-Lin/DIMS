'use client';

import { useState, useEffect, useCallback } from 'react';
import { dashboardService } from '@/services/dashboard';
import { DashboardStats, Product, StockMovement } from '@/types';

export function useDashboard() {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [lowStockProducts, setLowStockProducts] = useState<Product[]>([]);
  const [recentMovements, setRecentMovements] = useState<StockMovement[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchDashboard = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const [statsData, lowStock, movements] = await Promise.all([
        dashboardService.getStats(),
        dashboardService.getLowStock(),
        dashboardService.getRecentMovements(),
      ]);
      setStats(statsData);
      setLowStockProducts(lowStock);
      setRecentMovements(movements);
    } catch (err) {
      setError((err as { message: string }).message || 'Failed to fetch dashboard data');
    } finally {
      setIsLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchDashboard();
  }, [fetchDashboard]);

  return { stats, lowStockProducts, recentMovements, isLoading, error, refetch: fetchDashboard };
}
