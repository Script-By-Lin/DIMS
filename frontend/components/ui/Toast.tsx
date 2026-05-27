'use client';

import toast, { Toaster } from 'react-hot-toast';
import { CheckCircle, XCircle, AlertCircle } from 'lucide-react';

export function ToastProvider() {
  return (
    <Toaster
      position="top-right"
      toastOptions={{
        duration: 4000,
        style: {
          background: 'rgba(15, 23, 42, 0.95)',
          color: '#e2e8f0',
          border: '1px solid rgba(255, 255, 255, 0.1)',
          borderRadius: '16px',
          backdropFilter: 'blur(20px)',
          fontSize: '14px',
          padding: '12px 16px',
        },
      }}
    />
  );
}

export const showToast = {
  success: (message: string) =>
    toast.custom((t) => (
      <div
        className={`${
          t.visible ? 'animate-slide-in' : 'animate-slide-out'
        } flex items-center gap-3 rounded-2xl border border-emerald-500/20 bg-slate-900/95 px-4 py-3 shadow-2xl backdrop-blur-xl`}
      >
        <CheckCircle className="h-5 w-5 flex-shrink-0 text-emerald-400" />
        <p className="text-sm text-slate-200">{message}</p>
      </div>
    )),

  error: (message: string) =>
    toast.custom((t) => (
      <div
        className={`${
          t.visible ? 'animate-slide-in' : 'animate-slide-out'
        } flex items-center gap-3 rounded-2xl border border-rose-500/20 bg-slate-900/95 px-4 py-3 shadow-2xl backdrop-blur-xl`}
      >
        <XCircle className="h-5 w-5 flex-shrink-0 text-rose-400" />
        <p className="text-sm text-slate-200">{message}</p>
      </div>
    )),

  info: (message: string) =>
    toast.custom((t) => (
      <div
        className={`${
          t.visible ? 'animate-slide-in' : 'animate-slide-out'
        } flex items-center gap-3 rounded-2xl border border-blue-500/20 bg-slate-900/95 px-4 py-3 shadow-2xl backdrop-blur-xl`}
      >
        <AlertCircle className="h-5 w-5 flex-shrink-0 text-blue-400" />
        <p className="text-sm text-slate-200">{message}</p>
      </div>
    )),
};
