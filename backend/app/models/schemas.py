"""Pydantic schemas for API."""
from datetime import datetime
from typing import Dict, List, Optional, Any, Union

from pydantic import BaseModel, Field


class AnalysisConfig(BaseModel):
    """Analysis configuration."""
    text_column: Optional[str] = Field(None, description="Column name containing review text")
    language: Optional[str] = Field("auto", description="Language: auto, ar, en")
    min_length: int = Field(3, description="Minimum text length to process")
    remove_stopwords: bool = Field(True, description="Remove stopwords")
    normalize_arabic: bool = Field(True, description="Normalize Arabic text")
    extract_topics: bool = Field(True, description="Extract topics")
    num_topics: int = Field(5, ge=2, le=20, description="Number of topics to extract")
    
    class Config:
        json_schema_extra = {
            "example": {
                "text_column": "review_text",
                "language": "auto",
                "min_length": 3,
                "remove_stopwords": True,
                "normalize_arabic": True,
                "extract_topics": True,
                "num_topics": 5,
            }
        }


class JobResponse(BaseModel):
    """Job creation response."""
    job_id: str
    status: str
    filename: str
    created_at: datetime
    message: str = "Job created successfully"


class JobStatusResponse(BaseModel):
    """Job status response."""
    job_id: str
    status: str  # pending, processing, completed, failed
    progress: int = Field(0, ge=0, le=100)
    total_reviews: int = 0
    created_at: datetime
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None


class ReviewResult(BaseModel):
    """Individual review result."""
    review_id: Optional[str] = None
    original_text: str
    cleaned_text: Optional[str] = None
    language: str
    sentiment_label: str  # positive, neutral, negative
    sentiment_score: float = Field(..., ge=-1, le=1)
    confidence: float = Field(..., ge=0, le=1)
    topic_id: Optional[int] = None
    product_id: Optional[str] = None
    user_id: Optional[str] = None
    review_date: Optional[datetime] = None
    rating: Optional[int] = None
    source: Optional[str] = None


class TopicResult(BaseModel):
    """Topic result."""
    topic_id: int
    name: str
    keywords: List[str]
    count: int
    percentage: float
    representative_texts: List[str]


class SummaryStats(BaseModel):
    """Summary statistics."""
    total: int
    positive: float  # percentage
    neutral: float   # percentage
    negative: float  # percentage
    topics_count: int
    avg_confidence: float


class TimeSeriesPoint(BaseModel):
    """Time series data point."""
    date: str
    positive: int
    neutral: int
    negative: int
    total: int


class AnalysisResult(BaseModel):
    """Complete analysis result."""
    job_id: str
    summary: SummaryStats
    reviews: List[ReviewResult]
    topics: List[TopicResult]
    time_series: Optional[List[TimeSeriesPoint]] = None
    wordcloud_data: Optional[Dict[str, int]] = None
    ngrams: Optional[Dict[str, List[Dict[str, Any]]]] = None


class SingleAnalysisRequest(BaseModel):
    """Single text analysis request."""
    text: str = Field(..., min_length=1, description="Text to analyze")
    language: Optional[str] = Field("auto", description="Language: auto, ar, en")
    extract_keywords: bool = Field(True, description="Extract keywords")


class SingleAnalysisResponse(BaseModel):
    """Single text analysis response."""
    text: str
    language: str
    label: str  # positive, neutral, negative
    score: float = Field(..., ge=-1, le=1)
    confidence: float = Field(..., ge=0, le=1)
    topics: Optional[List[str]] = None
    keywords: Optional[List[str]] = None


class TopicResponse(BaseModel):
    """Topic response."""
    topic_id: int
    name: str
    keywords: List[str]
    count: int
    percentage: float
    representative_texts: List[str]


class ExportRequest(BaseModel):
    """Export request."""
    job_id: str
    format: str = Field("pdf", pattern="^(pdf|csv)$")
    sections: List[str] = Field(
        default=["summary", "reviews", "topics", "visualizations"],
        description="Sections to include in export"
    )


class FeedbackRequest(BaseModel):
    """Feedback request."""
    review_id: str
    corrected_label: str = Field(..., pattern="^(positive|neutral|negative)$")
    notes: Optional[str] = None


class ColumnStats(BaseModel):
    """Column statistics."""
    dtype: str
    non_null: int
    null_percent: float
    sample_values: List[Any]


class PreviewResponse(BaseModel):
    """File preview response."""
    filename: str
    total_rows: int
    columns: List[str]
    sample_rows: List[Dict[str, Any]]
    column_stats: Dict[str, ColumnStats]


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    version: str
    timestamp: datetime


class ErrorResponse(BaseModel):
    """Error response."""
    detail: str
    error_code: Optional[str] = None
