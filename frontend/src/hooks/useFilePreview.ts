import { useState, useCallback } from 'react';
import type { PreviewResponse } from '@/types';
import { previewFile } from '@/services/api';

interface UseFilePreviewReturn {
  isLoading: boolean;
  preview: PreviewResponse | null;
  error: string | null;
  loadPreview: (file: File, sampleSize?: number) => Promise<void>;
  reset: () => void;
}

export const useFilePreview = (): UseFilePreviewReturn => {
  const [isLoading, setIsLoading] = useState(false);
  const [preview, setPreview] = useState<PreviewResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const loadPreview = useCallback(async (file: File, sampleSize: number = 5) => {
    setIsLoading(true);
    setError(null);
    setPreview(null);

    try {
      const response = await previewFile(file, sampleSize);
      setPreview(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to preview file');
    } finally {
      setIsLoading(false);
    }
  }, []);

  const reset = useCallback(() => {
    setIsLoading(false);
    setPreview(null);
    setError(null);
  }, []);

  return {
    isLoading,
    preview,
    error,
    loadPreview,
    reset,
  };
};
