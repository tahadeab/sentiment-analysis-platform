export interface AnalysisConfig {
  text_column?: string;
  language: 'auto' | 'ar' | 'en';
  min_length: number;
  remove_stopwords: boolean;
  normalize_arabic: boolean;
  extract_topics: boolean;
  num_topics: number;
}

export interface JobResponse {
  job_id: string;
  status: string;
  filename: string;
  created_at: string;
  message: string;
}

export interface JobStatus {
  job_id: string;
  status: 'pending' | 'processing' | 'completed' | 'failed';
  progress: number;
  total_reviews: number;
  created_at: string;
  updated_at?: string;
  completed_at?: string;
  error_message?: string;
}

export interface ReviewResult {
  review_id?: string;
  original_text: string;
  cleaned_text?: string;
  language: string;
  sentiment_label: 'positive' | 'neutral' | 'negative';
  sentiment_score: number;
  confidence: number;
  topic_id?: number;
  product_id?: string;
  user_id?: string;
  review_date?: string;
  rating?: number;
  source?: string;
}

export interface TopicResult {
  topic_id: number;
  name: string;
  keywords: string[];
  count: number;
  percentage: number;
  representative_texts: string[];
}

export interface SummaryStats {
  total: number;
  positive: number;
  neutral: number;
  negative: number;
  topics_count: number;
  avg_confidence: number;
}

export interface TimeSeriesPoint {
  date: string;
  positive: number;
  neutral: number;
  negative: number;
  total: number;
}

export interface AnalysisResult {
  job_id: string;
  summary: SummaryStats;
  reviews: ReviewResult[];
  topics: TopicResult[];
  time_series?: TimeSeriesPoint[];
  wordcloud_data?: Record<string, number>;
  ngrams?: {
    bigrams: { text: string; value: number }[];
    trigrams: { text: string; value: number }[];
  };
}

export interface SingleAnalysisRequest {
  text: string;
  language?: 'auto' | 'ar' | 'en';
  extract_keywords?: boolean;
}

export interface SingleAnalysisResponse {
  text: string;
  language: string;
  label: 'positive' | 'neutral' | 'negative';
  score: number;
  confidence: number;
  topics?: string[];
  keywords?: string[];
}

export interface PreviewResponse {
  filename: string;
  total_rows: number;
  columns: string[];
  sample_rows: Record<string, unknown>[];
  column_stats: Record<string, {
    dtype: string;
    non_null: number;
    null_percent: number;
    sample_values: unknown[];
  }>;
}

export interface ExportRequest {
  job_id: string;
  format: 'pdf' | 'csv';
  sections: string[];
}
