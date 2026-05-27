'use client';

import React from 'react';
import { cn } from '@/utils/cn';

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  error?: string;
  helperText?: string;
  leftIcon?: React.ReactNode;
  rightIcon?: React.ReactNode;
  variant?: 'default' | 'error';
}

export default function Input({
  label,
  error,
  helperText,
  leftIcon,
  rightIcon,
  variant,
  className,
  id,
  ...props
}: InputProps) {
  const hasError = variant === 'error' || !!error;

  return (
    <div className="w-full">
      {label && (
        <label
          htmlFor={id}
          className="mb-1.5 block text-sm font-medium text-slate-300"
        >
          {label}
        </label>
      )}
      <div className="relative">
        {leftIcon && (
          <div className="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3 text-slate-500">
            {leftIcon}
          </div>
        )}
        <input
          id={id}
          className={cn(
            'w-full rounded-xl border bg-white/5 px-4 py-2.5 text-sm text-white placeholder-slate-500',
            'transition-all duration-200 ease-out',
            'focus:outline-none focus:ring-2 focus:ring-offset-1 focus:ring-offset-slate-900',
            hasError
              ? 'border-rose-500/50 focus:border-rose-500 focus:ring-rose-500/30'
              : 'border-white/10 hover:border-white/20 focus:border-indigo-500 focus:ring-indigo-500/30',
            leftIcon && 'pl-10',
            rightIcon && 'pr-10',
            className
          )}
          {...props}
        />
        {rightIcon && (
          <div className="absolute inset-y-0 right-0 flex items-center pr-3 text-slate-500">
            {rightIcon}
          </div>
        )}
      </div>
      {error && <p className="mt-1.5 text-xs text-rose-400">{error}</p>}
      {helperText && !error && <p className="mt-1.5 text-xs text-slate-500">{helperText}</p>}
    </div>
  );
}
