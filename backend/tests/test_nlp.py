"""NLP service tests."""
import pytest
import pandas as pd
from app.services.nlp_service import NLPService
from app.utils.text_preprocessing import TextPreprocessor


@pytest.fixture
def nlp_service():
    """Create NLP service fixture."""
    service = NLPService()
    return service


@pytest.fixture
def preprocessor():
    """Create text preprocessor fixture."""
    return TextPreprocessor()


def test_detect_language_arabic(nlp_service):
    """Test Arabic language detection."""
    text = "الخدمة ممتازة"
    lang = nlp_service.detect_language(text)
    assert lang == "ar"


def test_detect_language_english(nlp_service):
    """Test English language detection."""
    text = "This is great!"
    lang = nlp_service.detect_language(text)
    assert lang == "en"


def test_preprocess_arabic(preprocessor):
    """Test Arabic text preprocessing."""
    text = "الخدمة ممتازة جداً!!!"
    cleaned = preprocessor.preprocess(text, "ar")
    assert "!!!" not in cleaned
    assert len(cleaned) > 0


def test_preprocess_english(preprocessor):
    """Test English text preprocessing."""
    text = "This is AMAZING!!! http://test.com"
    cleaned = preprocessor.preprocess(text, "en")
    assert "http" not in cleaned
    assert "!!!" not in cleaned
    assert cleaned.islower()


def test_normalize_arabic(preprocessor):
    """Test Arabic normalization."""
    text = "آإأا"
    normalized = preprocessor._normalize_arabic(text)
    assert all(c == "ا" for c in normalized)


def test_extract_keywords(preprocessor):
    """Test keyword extraction."""
    text = "service quality product amazing service"
    keywords = preprocessor.extract_keywords(text, "en", top_n=3)
    assert len(keywords) <= 3
    assert "service" in keywords


@pytest.mark.asyncio
async def test_analyze_single(nlp_service):
    """Test single text analysis."""
    await nlp_service.initialize()
    
    result = await nlp_service.analyze_single(
        text="This is a great product!",
        language="en",
    )
    
    assert "label" in result
    assert "score" in result
    assert "confidence" in result
    assert result["language"] == "en"
    assert result["label"] in ["positive", "neutral", "negative"]


@pytest.mark.asyncio
async def test_analyze_single_empty(nlp_service):
    """Test empty text analysis."""
    await nlp_service.initialize()
    
    result = await nlp_service.analyze_single(text="", language="en")
    
    assert result["label"] == "neutral"
    assert result["confidence"] == 0.0


def test_rule_based_sentiment(nlp_service):
    """Test rule-based sentiment fallback."""
    # Positive
    label, score, confidence = nlp_service._rule_based_sentiment(
        "excellent great amazing", "en"
    )
    assert label == "positive"
    assert score > 0
    
    # Negative
    label, score, confidence = nlp_service._rule_based_sentiment(
        "terrible bad awful", "en"
    )
    assert label == "negative"
    assert score < 0
    
    # Neutral
    label, score, confidence = nlp_service._rule_based_sentiment(
        "the product is here", "en"
    )
    assert label == "neutral"
