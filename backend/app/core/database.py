"""Database configuration."""
from datetime import datetime
from typing import AsyncGenerator, List, Optional
from uuid import uuid4

from sqlalchemy import String, Text, Float, Integer, DateTime, JSON, select
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

from app.core.config import settings


class Base(DeclarativeBase):
    """Base model."""
    pass


class JobModel(Base):
    """Job model for tracking analysis jobs."""
    __tablename__ = "jobs"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    status: Mapped[str] = mapped_column(String(20), default="pending")  # pending, processing, completed, failed
    filename: Mapped[str] = mapped_column(String(255))
    file_path: Mapped[str] = mapped_column(String(500))
    config: Mapped[dict] = mapped_column(JSON, default=dict)
    
    # Results
    total_reviews: Mapped[int] = mapped_column(Integer, default=0)
    positive_count: Mapped[int] = mapped_column(Integer, default=0)
    neutral_count: Mapped[int] = mapped_column(Integer, default=0)
    negative_count: Mapped[int] = mapped_column(Integer, default=0)
    topics_count: Mapped[int] = mapped_column(Integer, default=0)
    results: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    
    # Metadata
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    completed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    error_message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)


class ReviewModel(Base):
    """Individual review model."""
    __tablename__ = "reviews"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    job_id: Mapped[str] = mapped_column(String(36), index=True)
    review_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    product_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    user_id: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    source: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    
    # Content
    original_text: Mapped[str] = mapped_column(Text)
    cleaned_text: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    language: Mapped[str] = mapped_column(String(10), default="unknown")
    
    # Sentiment
    sentiment_label: Mapped[str] = mapped_column(String(20))  # positive, neutral, negative
    sentiment_score: Mapped[float] = mapped_column(Float)
    confidence: Mapped[float] = mapped_column(Float)
    
    # Topic
    topic_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    
    # Metadata
    review_date: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    rating: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class TopicModel(Base):
    """Topic model."""
    __tablename__ = "topics"
    
    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    job_id: Mapped[str] = mapped_column(String(36), index=True)
    topic_id: Mapped[int] = mapped_column(Integer)
    name: Mapped[str] = mapped_column(String(200))
    keywords: Mapped[list] = mapped_column(JSON)
    count: Mapped[int] = mapped_column(Integer, default=0)
    percentage: Mapped[float] = mapped_column(Float, default=0.0)
    representative_texts: Mapped[list] = mapped_column(JSON, default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


# Create engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    future=True,
)

# Create session factory
async_session = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def init_db():
    """Initialize database tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Get database session."""
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


# Job CRUD operations
async def create_job(session: AsyncSession, filename: str, file_path: str, config: dict) -> JobModel:
    """Create a new job."""
    job = JobModel(
        filename=filename,
        file_path=file_path,
        config=config,
    )
    session.add(job)
    await session.flush()
    return job


async def get_job(session: AsyncSession, job_id: str) -> Optional[JobModel]:
    """Get job by ID."""
    result = await session.execute(select(JobModel).where(JobModel.id == job_id))
    return result.scalar_one_or_none()


async def update_job_status(
    session: AsyncSession,
    job_id: str,
    status: str,
    error_message: Optional[str] = None,
    results: Optional[dict] = None,
) -> Optional[JobModel]:
    """Update job status."""
    job = await get_job(session, job_id)
    if job:
        job.status = status
        if error_message:
            job.error_message = error_message
        if results:
            job.results = results
            job.total_reviews = results.get("summary", {}).get("total", 0)
            job.positive_count = int(results.get("summary", {}).get("positive", 0) * job.total_reviews)
            job.neutral_count = int(results.get("summary", {}).get("neutral", 0) * job.total_reviews)
            job.negative_count = int(results.get("summary", {}).get("negative", 0) * job.total_reviews)
            job.topics_count = results.get("summary", {}).get("topics_count", 0)
        if status in ["completed", "failed"]:
            job.completed_at = datetime.utcnow()
        job.updated_at = datetime.utcnow()
        await session.flush()
    return job


async def save_reviews(session: AsyncSession, job_id: str, reviews_data: List[dict]):
    """Save reviews to database."""
    reviews = []
    for data in reviews_data:
        review = ReviewModel(
            job_id=job_id,
            review_id=data.get("review_id"),
            product_id=data.get("product_id"),
            user_id=data.get("user_id"),
            source=data.get("source"),
            original_text=data["original_text"],
            cleaned_text=data.get("cleaned_text"),
            language=data.get("language", "unknown"),
            sentiment_label=data["sentiment_label"],
            sentiment_score=data["sentiment_score"],
            confidence=data["confidence"],
            topic_id=data.get("topic_id"),
            review_date=data.get("review_date"),
            rating=data.get("rating"),
        )
        reviews.append(review)
    
    session.add_all(reviews)
    await session.flush()


async def save_topics(session: AsyncSession, job_id: str, topics_data: List[dict]):
    """Save topics to database."""
    topics = []
    for data in topics_data:
        topic = TopicModel(
            job_id=job_id,
            topic_id=data["topic_id"],
            name=data["name"],
            keywords=data["keywords"],
            count=data.get("count", 0),
            percentage=data.get("percentage", 0.0),
            representative_texts=data.get("representative_texts", []),
        )
        topics.append(topic)
    
    session.add_all(topics)
    await session.flush()
