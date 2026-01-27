import axios from 'axios';
import type {
  AnalysisConfig,
  JobResponse,
  JobStatus,
  AnalysisResult,
  SingleAnalysisRequest,
  SingleAnalysisResponse,
  TopicResult,
  PreviewResponse,
  ExportRequest,
} from '@/types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'multipart/form-data',
  },
  timeout: 300000, // 5 minutes for large uploads
});

// Upload file for analysis
export const uploadFile = async (
  file: File,
  config: AnalysisConfig
): Promise<JobResponse> => {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('config', JSON.stringify(config));

  const response = await api.post<JobResponse>('/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  });
  return response.data;
};

// Get job status
export const getJobStatus = async (jobId: string): Promise<JobStatus> => {
  const response = await api.get<JobStatus>(`/jobs/${jobId}/status`);
  return response.data;
};

// Get job results
export const getJobResult = async (jobId: string): Promise<AnalysisResult> => {
  const response = await api.get<AnalysisResult>(`/jobs/${jobId}/result`);
  return response.data;
};

// Analyze single text
export const analyzeSingleText = async (
  request: SingleAnalysisRequest
): Promise<SingleAnalysisResponse> => {
  const response = await api.post<SingleAnalysisResponse>('/analyze', request, {
    headers: { 'Content-Type': 'application/json' },
  });
  return response.data;
};

// Get topics for a job
export const getTopics = async (
  jobId: string,
  topN: number = 10
): Promise<TopicResult[]> => {
  const response = await api.get<TopicResult[]>(`/topics`, {
    params: { job_id: jobId, top_n: topN },
  });
  return response.data;
};

// Preview file
export const previewFile = async (
  file: File,
  sampleSize: number = 5
): Promise<PreviewResponse> => {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('sample_size', sampleSize.toString());

  const response = await api.post<PreviewResponse>('/preview', formData, {
    headers: { 'Content-Type': 'multipart/form-data' },
  });
  return response.data;
};

// Export results
export const exportResults = async (request: ExportRequest): Promise<Blob> => {
  const response = await api.post('/export', request, {
    headers: { 'Content-Type': 'application/json' },
    responseType: 'blob',
  });
  return response.data;
};

// Submit feedback
export const submitFeedback = async (
  reviewId: string,
  correctedLabel: 'positive' | 'neutral' | 'negative',
  notes?: string
): Promise<void> => {
  await api.post('/feedback', {
    review_id: reviewId,
    corrected_label: correctedLabel,
    notes,
  }, {
    headers: { 'Content-Type': 'application/json' },
  });
};

// Health check
export const healthCheck = async (): Promise<{ status: string; version: string }> => {
  const response = await api.get('/health');
  return response.data;
};

export default api;
