"""API routes."""
import os
import uuid
from datetime import datetime
from pathlib import Path
from typing import List, Optional

import pandas as pd
from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile, BackgroundTasks
from fastapi.responses import FileResponse, JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings, UPLOADS_DIR, EXPORTS_DIR
from app.core.database import (
    get_db,
    create_job,
    get_job,
    update_job_status,
    save_reviews,
    save_topics,
    JobModel,
)
from app.models.schemas import (
    AnalysisConfig,
    JobResponse,
    JobStatusResponse,
    AnalysisResult,
    SingleAnalysisRequest,
    SingleAnalysisResponse,
    TopicResponse,
    ExportRequest,
    FeedbackRequest,
    PreviewResponse,
    HealthResponse,
)
from app.services.nlp_service import nlp_service
from app.services.file_service import file_service
from app.services.export_service import export_service
from app.utils.validators import validate_file_extension, validate_file_size

router = APIRouter()


@router.post("/upload", response_model=JobResponse)
async def upload_file(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    config: str = Form("{}"),
    session: AsyncSession = Depends(get_db),
):
    """Upload a file for analysis."""
    # Validate file
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    validate_file_extension(file.filename)
    
    # Read file content for size validation
    content = await file.read()
    validate_file_size(len(content))
    
    # Parse config
    import json
    try:
        config_dict = json.loads(config)
        analysis_config = AnalysisConfig(**config_dict)
    except json.JSONDecodeError:
        analysis_config = AnalysisConfig()
    
    # Save file
    file_id = str(uuid.uuid4())
    file_ext = Path(file.filename).suffix
    safe_filename = f"{file_id}{file_ext}"
    file_path = UPLOADS_DIR / safe_filename
    
    with open(file_path, "wb") as f:
        f.write(content)
    
    # Create job
    job = await create_job(
        session=session,
        filename=file.filename,
        file_path=str(file_path),
        config=analysis_config.dict(),
    )
    
    # Start processing in background
    background_tasks.add_task(
        process_file_job,
        job.id,
        str(file_path),
        analysis_config,
    )
    
    return JobResponse(
        job_id=job.id,
        status=job.status,
        filename=job.filename,
        created_at=job.created_at,
    )


@router.get("/jobs/{job_id}/status", response_model=JobStatusResponse)
async def get_job_status(
    job_id: str,
    session: AsyncSession = Depends(get_db),
):
    """Get job status and progress."""
    job = await get_job(session, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Calculate progress
    progress = 0
    if job.status == "completed":
        progress = 100
    elif job.status == "processing" and job.total_reviews > 0:
        # Estimate progress based on results
        progress = 50  # Processing
    
    return JobStatusResponse(
        job_id=job.id,
        status=job.status,
        progress=progress,
        total_reviews=job.total_reviews,
        created_at=job.created_at,
        updated_at=job.updated_at,
        completed_at=job.completed_at,
        error_message=job.error_message,
    )


@router.get("/jobs/{job_id}/result", response_model=AnalysisResult)
async def get_job_result(
    job_id: str,
    session: AsyncSession = Depends(get_db),
):
    """Get job results."""
    job = await get_job(session, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if job.status != "completed":
        raise HTTPException(
            status_code=400,
            detail=f"Job is not completed yet. Current status: {job.status}"
        )
    
    if not job.results:
        raise HTTPException(status_code=404, detail="Results not found")
    
    return AnalysisResult(**job.results)


@router.post("/analyze", response_model=SingleAnalysisResponse)
async def analyze_single_text(
    request: SingleAnalysisRequest,
):
    """Analyze a single text for sentiment and topics."""
    try:
        result = await nlp_service.analyze_single(
            text=request.text,
            language=request.language,
        )
        return SingleAnalysisResponse(
            text=request.text,
            language=result["language"],
            label=result["label"],
            score=result["score"],
            confidence=result["confidence"],
            topics=result.get("topics", []),
            keywords=result.get("keywords", []),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/topics", response_model=List[TopicResponse])
async def get_topics(
    job_id: str,
    top_n: int = Query(10, ge=1, le=50),
    session: AsyncSession = Depends(get_db),
):
    """Get topics for a job."""
    from sqlalchemy import select
    from app.core.database import TopicModel
    
    result = await session.execute(
        select(TopicModel)
        .where(TopicModel.job_id == job_id)
        .order_by(TopicModel.percentage.desc())
        .limit(top_n)
    )
    topics = result.scalars().all()
    
    return [
        TopicResponse(
            topic_id=t.topic_id,
            name=t.name,
            keywords=t.keywords,
            count=t.count,
            percentage=t.percentage,
            representative_texts=t.representative_texts,
        )
        for t in topics
    ]


@router.post("/export")
async def export_results(
    request: ExportRequest,
    session: AsyncSession = Depends(get_db),
):
    """Export job results as PDF or CSV."""
    job = await get_job(session, request.job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if not job.results:
        raise HTTPException(status_code=404, detail="Results not found")
    
    try:
        if request.format.lower() == "pdf":
            file_path = await export_service.export_pdf(
                job=job,
                sections=request.sections,
            )
            media_type = "application/pdf"
            filename = f"analysis_report_{request.job_id}.pdf"
        elif request.format.lower() == "csv":
            file_path = await export_service.export_csv(
                job=job,
                include_reviews="reviews" in request.sections,
                include_topics="topics" in request.sections,
            )
            media_type = "text/csv"
            filename = f"analysis_data_{request.job_id}.csv"
        else:
            raise HTTPException(status_code=400, detail="Unsupported format")
        
        return FileResponse(
            path=file_path,
            media_type=media_type,
            filename=filename,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Export failed: {str(e)}")


@router.post("/feedback")
async def submit_feedback(
    request: FeedbackRequest,
    session: AsyncSession = Depends(get_db),
):
    """Submit feedback for model improvement."""
    # Store feedback for future model retraining
    # This is a placeholder - implement actual feedback storage
    return {"message": "Feedback received", "review_id": request.review_id}


@router.post("/preview", response_model=PreviewResponse)
async def preview_file(
    file: UploadFile = File(...),
    sample_size: int = Form(5),
):
    """Preview file contents before processing."""
    try:
        content = await file.read()
        preview_data = await file_service.get_preview(content, file.filename, sample_size)
        return PreviewResponse(
            filename=file.filename,
            total_rows=preview_data["total_rows"],
            columns=preview_data["columns"],
            sample_rows=preview_data["sample_rows"],
            column_stats=preview_data.get("column_stats", {}),
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Preview failed: {str(e)}")


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        version=settings.VERSION,
        timestamp=datetime.utcnow(),
    )


# Background task for processing
async def process_file_job(job_id: str, file_path: str, config: AnalysisConfig):
    """Process file job in background."""
    from app.core.database import async_session
    
    async with async_session() as session:
        try:
            await update_job_status(session, job_id, "processing")
            
            # Read file
            df = await file_service.read_file(file_path, config)
            
            # Process reviews
            results = await nlp_service.process_batch(
                df=df,
                text_column=config.text_column or "review_text",
                language=config.language,
                batch_size=settings.BATCH_SIZE,
            )
            
            # Save reviews to database
            await save_reviews(session, job_id, results["reviews"])
            
            # Save topics to database
            await save_topics(session, job_id, results["topics"])
            
            # Update job with results
            await update_job_status(session, job_id, "completed", results=results)
            
        except Exception as e:
            import traceback
            error_msg = f"{str(e)}\n{traceback.format_exc()}"
            await update_job_status(session, job_id, "failed", error_message=error_msg)
