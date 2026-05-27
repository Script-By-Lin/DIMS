'use client';

import React from 'react';
import { cn } from '@/utils/cn';
import { TrendingUp, TrendingDown } from 'lucide-react';

interface StatCardProps {
  title: string;
  value: string | number;
  change?: number;
  icon: React.ReactNode;
  variant?: 'indigo' | 'violet' | 'emerald' | 'amber' | 'rose';
  id?: string;
}

const iconBgStyles: Record<string, string> = {
  indigo: 'bg-indigo-500/20 text-indigo-400',
  violet: 'bg-violet-500/20 text-violet-400',
  emerald: 'bg-emerald-500/20 text-emerald-400',
  amber: 'bg-amber-500/20 text-amber-400',
  rose: 'bg-rose-500/20 text-rose-400',
};

export default function StatCard({ title, value, change, icon, variant = 'indigo', id }: StatCardProps) {
  return (
    <div
      id={id}
      className={cn(
        'group relative overflow-hidden rounded-2xl border border-white/10 bg-white/5 p-6 backdrop-blur-xl',
        'transition-all duration-300 ease-out',
        'hover:-translate-y-0.5 hover:border-white/20 hover:shadow-lg hover:shadow-black/20'
      )}
    >
      {/* Gradient glow on hover */}
      <div className={cn(
        'absolute -right-4 -top-4 h-24 w-24 rounded-full opacity-0 blur-2xl transition-opacity duration-500 group-hover:opacity-20',
        variant === 'indigo' && 'bg-indigo-500',
        variant === 'violet' && 'bg-violet-500',
        variant === 'emerald' && 'bg-emerald-500',
        variant === 'amber' && 'bg-amber-500',
        variant === 'rose' && 'bg-rose-500',
      )} />

      <div className="relative flex items-start justify-between">
        <div>
          <p className="text-sm font-medium text-slate-400">{title}</p>
          <p className="mt-2 text-3xl font-bold text-white">{value}</p>
          {change !== undefined && (
            <div className="mt-2 flex items-center gap-1">
              {change >= 0 ? (
                <TrendingUp className="h-3.5 w-3.5 text-emerald-400" />
              ) : (
                <TrendingDown className="h-3.5 w-3.5 text-rose-400" />
              )}
              <span
                className={cn(
                  'text-xs font-medium',
                  change >= 0 ? 'text-emerald-400' : 'text-rose-400'
                )}
              >
                {change >= 0 ? '+' : ''}{change}%
              </span>
              <span className="text-xs text-slate-500">vs last month</span>
            </div>
          )}
        </div>
        <div className={cn('rounded-xl p-3', iconBgStyles[variant])}>
          {icon}
        </div>
      </div>
    </div>
  );
}
