import { useState, useCallback, useRef, useEffect } from 'react';
import type { AnalysisConfig, JobResponse, JobStatus, AnalysisResult } from '@/types';
import { uploadFile, getJobStatus, getJobResult } from '@/services/api';

interface UseAnalysisReturn {
  isUploading: boolean;
  isProcessing: boolean;
  progress: number;
  jobId: string | null;
  status: JobStatus | null;
  result: AnalysisResult | null;
  error: string | null;
  uploadFile: (file: File, config: AnalysisConfig) => Promise<void>;
  reset: () => void;
}

const POLLING_INTERVAL = 2000; // 2 seconds
const MAX_POLLING_TIME = 10 * 60 * 1000; // 10 minutes

export const useAnalysis = (): UseAnalysisReturn => {
  const [isUploading, setIsUploading] = useState(false);
  const [isProcessing, setIsProcessing] = useState(false);
  const [progress, setProgress] = useState(0);
  const [jobId, setJobId] = useState<string | null>(null);
  const [status, setStatus] = useState<JobStatus | null>(null);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [error, setError] = useState<string | null>(null);

  const pollingRef = useRef<ReturnType<typeof setInterval> | null>(null);
  const startTimeRef = useRef<number>(0);

  const stopPolling = useCallback(() => {
    if (pollingRef.current) {
      clearInterval(pollingRef.current);
      pollingRef.current = null;
    }
  }, []);

  const pollStatus = useCallback(async (id: string) => {
    try {
      const jobStatus = await getJobStatus(id);
      setStatus(jobStatus);
      setProgress(jobStatus.progress);

      if (jobStatus.status === 'completed') {
        stopPolling();
        setIsProcessing(false);
        const analysisResult = await getJobResult(id);
        setResult(analysisResult);
      } else if (jobStatus.status === 'failed') {
        stopPolling();
        setIsProcessing(false);
        setError(jobStatus.error_message || 'Analysis failed');
      } else if (Date.now() - startTimeRef.current > MAX_POLLING_TIME) {
        stopPolling();
        setIsProcessing(false);
        setError('Analysis timed out. Please try again.');
      }
    } catch (err) {
      stopPolling();
      setIsProcessing(false);
      setError(err instanceof Error ? err.message : 'Failed to get job status');
    }
  }, [stopPolling]);

  const startPolling = useCallback((id: string) => {
    startTimeRef.current = Date.now();
    pollingRef.current = setInterval(() => pollStatus(id), POLLING_INTERVAL);
  }, [pollStatus]);

  const handleUpload = useCallback(async (file: File, config: AnalysisConfig) => {
    setIsUploading(true);
    setError(null);
    setResult(null);
    setProgress(0);

    try {
      const response: JobResponse = await uploadFile(file, config);
      setJobId(response.job_id);
      setIsUploading(false);
      setIsProcessing(true);
      startPolling(response.job_id);
    } catch (err) {
      setIsUploading(false);
      setError(err instanceof Error ? err.message : 'Upload failed');
    }
  }, [startPolling]);

  const reset = useCallback(() => {
    stopPolling();
    setIsUploading(false);
    setIsProcessing(false);
    setProgress(0);
    setJobId(null);
    setStatus(null);
    setResult(null);
    setError(null);
  }, [stopPolling]);

  useEffect(() => {
    return () => {
      stopPolling();
    };
  }, [stopPolling]);

  return {
    isUploading,
    isProcessing,
    progress,
    jobId,
    status,
    result,
    error,
    uploadFile: handleUpload,
    reset,
  };
};
