"""Validation utilities."""
import os
from pathlib import Path

from fastapi import HTTPException

from app.core.config import settings


def validate_file_extension(filename: str) -> None:
    """Validate file extension."""
    ext = Path(filename).suffix.lower()
    if ext not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"File type '{ext}' not allowed. Allowed types: {', '.join(settings.ALLOWED_EXTENSIONS)}"
        )


def validate_file_size(size_bytes: int) -> None:
    """Validate file size."""
    max_size = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024
    if size_bytes > max_size:
        raise HTTPException(
            status_code=400,
            detail=f"File size exceeds maximum allowed size of {settings.MAX_UPLOAD_SIZE_MB}MB"
        )


def sanitize_filename(filename: str) -> str:
    """Sanitize filename for safe storage."""
    # Remove path components
    filename = os.path.basename(filename)
    
    # Remove special characters
    filename = ''.join(c for c in filename if c.isalnum() or c in '._-')
    
    # Ensure not empty
    if not filename:
        filename = "unnamed_file"
    
    return filename


def validate_column_mapping(columns: list, text_column: str) -> bool:
    """Validate that text column exists in columns."""
    column_lower = [c.lower() for c in columns]
    return text_column.lower() in column_lower
