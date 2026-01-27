import { useState, useCallback } from 'react';
import type { SingleAnalysisRequest, SingleAnalysisResponse } from '@/types';
import { analyzeSingleText } from '@/services/api';

interface UseSingleAnalysisReturn {
  isAnalyzing: boolean;
  result: SingleAnalysisResponse | null;
  error: string | null;
  analyze: (text: string, language?: 'auto' | 'ar' | 'en') => Promise<void>;
  reset: () => void;
}

export const useSingleAnalysis = (): UseSingleAnalysisReturn => {
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState<SingleAnalysisResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const analyze = useCallback(async (text: string, language: 'auto' | 'ar' | 'en' = 'auto') => {
    if (!text.trim()) {
      setError('Please enter text to analyze');
      return;
    }

    setIsAnalyzing(true);
    setError(null);
    setResult(null);

    try {
      const request: SingleAnalysisRequest = {
        text: text.trim(),
        language,
        extract_keywords: true,
      };
      const response = await analyzeSingleText(request);
      setResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Analysis failed');
    } finally {
      setIsAnalyzing(false);
    }
  }, []);

  const reset = useCallback(() => {
    setIsAnalyzing(false);
    setResult(null);
    setError(null);
  }, []);

  return {
    isAnalyzing,
    result,
    error,
    analyze,
    reset,
  };
};
