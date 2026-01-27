"""File service tests."""
import pytest
import pandas as pd
import json
import os
from app.services.file_service import FileService
from app.models.schemas import AnalysisConfig


@pytest.fixture
def file_service():
    """Create file service fixture."""
    return FileService()


@pytest.fixture
def sample_csv(tmp_path):
    """Create sample CSV file."""
    df = pd.DataFrame({
        'review_id': [1, 2, 3],
        'review_text': ['Great product!', 'Not good', 'Average'],
        'rating': [5, 2, 3],
    })
    file_path = tmp_path / "test.csv"
    df.to_csv(file_path, index=False)
    return str(file_path)


@pytest.fixture
def sample_json(tmp_path):
    """Create sample JSON file."""
    data = [
        {'review_id': 1, 'review_text': 'Great product!', 'rating': 5},
        {'review_id': 2, 'review_text': 'Not good', 'rating': 2},
    ]
    file_path = tmp_path / "test.json"
    with open(file_path, 'w') as f:
        json.dump(data, f)
    return str(file_path)


@pytest.mark.asyncio
async def test_read_csv(file_service, sample_csv):
    """Test CSV file reading."""
    config = AnalysisConfig()
    df = await file_service.read_file(sample_csv, config)
    
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 3
    assert 'review_text' in df.columns


@pytest.mark.asyncio
async def test_read_json(file_service, sample_json):
    """Test JSON file reading."""
    config = AnalysisConfig()
    df = await file_service.read_file(sample_json, config)
    
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2


def test_validate_file_extension():
    """Test file extension validation."""
    from app.utils.validators import validate_file_extension
    
    # Valid extensions
    validate_file_extension("test.csv")
    validate_file_extension("test.json")
    validate_file_extension("test.xlsx")
    
    # Invalid extension
    with pytest.raises(Exception):
        validate_file_extension("test.exe")


def test_validate_file_size():
    """Test file size validation."""
    from app.utils.validators import validate_file_size
    from app.core.config import settings
    
    # Valid size
    validate_file_size(1024)  # 1KB
    
    # Invalid size
    max_size = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024 + 1
    with pytest.raises(Exception):
        validate_file_size(max_size)


def test_sanitize_filename():
    """Test filename sanitization."""
    from app.utils.validators import sanitize_filename
    
    # Normal filename
    assert sanitize_filename("test.csv") == "test.csv"
    
    # Path traversal attempt
    assert ".." not in sanitize_filename("../../etc/passwd")
    
    # Special characters
    assert sanitize_filename("test<file>.csv") == "testfile.csv"
