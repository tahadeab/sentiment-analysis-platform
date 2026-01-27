"""API endpoint tests."""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data


def test_root():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data


def test_analyze_single_text():
    """Test single text analysis endpoint."""
    request_data = {
        "text": "This product is amazing!",
        "language": "en",
        "extract_keywords": True,
    }
    response = client.post("/api/v1/analyze", json=request_data)
    assert response.status_code == 200
    data = response.json()
    assert "label" in data
    assert "score" in data
    assert "confidence" in data
    assert data["language"] == "en"


def test_analyze_arabic_text():
    """Test Arabic text analysis."""
    request_data = {
        "text": "الخدمة ممتازة جداً",
        "language": "ar",
    }
    response = client.post("/api/v1/analyze", json=request_data)
    assert response.status_code == 200
    data = response.json()
    assert "label" in data
    assert data["language"] == "ar"


def test_analyze_empty_text():
    """Test empty text validation."""
    request_data = {"text": ""}
    response = client.post("/api/v1/analyze", json=request_data)
    assert response.status_code == 422  # Validation error


def test_get_job_status_not_found():
    """Test getting status for non-existent job."""
    response = client.get("/api/v1/jobs/nonexistent/status")
    assert response.status_code == 404


def test_get_job_result_not_found():
    """Test getting result for non-existent job."""
    response = client.get("/api/v1/jobs/nonexistent/result")
    assert response.status_code == 404
