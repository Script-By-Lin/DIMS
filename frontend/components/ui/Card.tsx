'use client';

import React from 'react';
import { cn } from '@/utils/cn';

interface CardProps {
  children: React.ReactNode;
  className?: string;
  title?: string;
  subtitle?: string;
  footer?: React.ReactNode;
  headerAction?: React.ReactNode;
  hover?: boolean;
  id?: string;
}

export default function Card({
  children,
  className,
  title,
  subtitle,
  footer,
  headerAction,
  hover = false,
  id,
}: CardProps) {
  return (
    <div
      id={id}
      className={cn(
        'rounded-2xl border border-white/10 bg-white/5 backdrop-blur-xl',
        'transition-all duration-300 ease-out',
        hover && 'hover:-translate-y-0.5 hover:border-white/20 hover:shadow-lg hover:shadow-black/20',
        className
      )}
    >
      {(title || headerAction) && (
        <div className="flex items-center justify-between border-b border-white/10 px-6 py-4">
          <div>
            {title && <h3 className="text-base font-semibold text-white">{title}</h3>}
            {subtitle && <p className="mt-0.5 text-sm text-slate-400">{subtitle}</p>}
          </div>
          {headerAction && <div>{headerAction}</div>}
        </div>
      )}
      <div className="px-6 py-4">{children}</div>
      {footer && (
        <div className="border-t border-white/10 px-6 py-4">{footer}</div>
      )}
    </div>
  );
}
