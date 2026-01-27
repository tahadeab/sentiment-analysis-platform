"""NLP Service for sentiment analysis and topic modeling."""
import asyncio
import logging
import re
from typing import Dict, List, Optional, Tuple, Any
from collections import Counter

import numpy as np
import pandas as pd
from langdetect import detect, LangDetectException

from app.core.config import settings
from app.utils.text_preprocessing import TextPreprocessor

logger = logging.getLogger(__name__)


class NLPService:
    """NLP Service for sentiment analysis and topic modeling."""
    
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.sentiment_model_ar = None
        self.sentiment_model_en = None
        self.sentiment_tokenizer_ar = None
        self.sentiment_tokenizer_en = None
        self.embedding_model = None
        self.topic_model = None
        self._initialized = False
        
    async def initialize(self):
        """Initialize NLP models."""
        if self._initialized:
            return
            
        logger.info("Initializing NLP models...")
        
        try:
            # Import transformers here to avoid loading at module level
            from transformers import AutoTokenizer, AutoModelForSequenceClassification
            from sentence_transformers import SentenceTransformer
            
            # Load Arabic sentiment model
            logger.info(f"Loading Arabic sentiment model: {settings.SENTIMENT_MODEL_AR}")
            self.sentiment_tokenizer_ar = AutoTokenizer.from_pretrained(
                settings.SENTIMENT_MODEL_AR,
                cache_dir=str(settings.MODELS_DIR),
            )
            self.sentiment_model_ar = AutoModelForSequenceClassification.from_pretrained(
                settings.SENTIMENT_MODEL_AR,
                cache_dir=str(settings.MODELS_DIR),
            )
            self.sentiment_model_ar.eval()
            
            # Load English sentiment model
            logger.info(f"Loading English sentiment model: {settings.SENTIMENT_MODEL_EN}")
            self.sentiment_tokenizer_en = AutoTokenizer.from_pretrained(
                settings.SENTIMENT_MODEL_EN,
                cache_dir=str(settings.MODELS_DIR),
            )
            self.sentiment_model_en = AutoModelForSequenceClassification.from_pretrained(
                settings.SENTIMENT_MODEL_EN,
                cache_dir=str(settings.MODELS_DIR),
            )
            self.sentiment_model_en.eval()
            
            # Load embedding model
            logger.info(f"Loading embedding model: {settings.EMBEDDING_MODEL}")
            self.embedding_model = SentenceTransformer(
                settings.EMBEDDING_MODEL,
                cache_folder=str(settings.MODELS_DIR),
            )
            
            self._initialized = True
            logger.info("NLP models initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize NLP models: {e}")
            # Initialize with fallback mode
            self._initialized = True
            logger.warning("Running in fallback mode with rule-based sentiment")
    
    async def shutdown(self):
        """Cleanup resources."""
        logger.info("Shutting down NLP service...")
        self._initialized = False
    
    def detect_language(self, text: str) -> str:
        """Detect text language."""
        try:
            lang = detect(text)
            return "ar" if lang == "ar" else "en"
        except LangDetectException:
            # Fallback: check for Arabic characters
            arabic_pattern = re.compile(r'[\u0600-\u06FF]')
            return "ar" if arabic_pattern.search(text) else "en"
    
    async def analyze_single(
        self,
        text: str,
        language: Optional[str] = "auto",
    ) -> Dict[str, Any]:
        """Analyze a single text."""
        if not text or len(text.strip()) < 3:
            return {
                "label": "neutral",
                "score": 0.0,
                "confidence": 0.0,
                "language": "unknown",
                "topics": [],
                "keywords": [],
            }
        
        # Detect language
        if language == "auto":
            language = self.detect_language(text)
        
        # Preprocess
        cleaned_text = self.preprocessor.preprocess(text, language)
        
        # Analyze sentiment
        label, score, confidence = await self._predict_sentiment(cleaned_text, language)
        
        # Extract keywords
        keywords = self.preprocessor.extract_keywords(cleaned_text, language, top_n=5)
        
        return {
            "label": label,
            "score": score,
            "confidence": confidence,
            "language": language,
            "cleaned_text": cleaned_text,
            "topics": [],  # Single text doesn't have topics
            "keywords": keywords,
        }
    
    async def _predict_sentiment(
        self,
        text: str,
        language: str,
    ) -> Tuple[str, float, float]:
        """Predict sentiment using appropriate model."""
        try:
            import torch
            
            if language == "ar" and self.sentiment_model_ar:
                tokenizer = self.sentiment_tokenizer_ar
                model = self.sentiment_model_ar
                label_map = {0: "negative", 1: "neutral", 2: "positive"}
            elif self.sentiment_model_en:
                tokenizer = self.sentiment_tokenizer_en
                model = self.sentiment_model_en
                label_map = {0: "negative", 1: "positive"}  # SST-2 binary
            else:
                # Fallback to rule-based
                return self._rule_based_sentiment(text, language)
            
            # Tokenize
            inputs = tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                max_length=512,
                padding=True,
            )
            
            # Predict
            with torch.no_grad():
                outputs = model(**inputs)
                probabilities = torch.softmax(outputs.logits, dim=1)
                predicted_class = torch.argmax(probabilities, dim=1).item()
                confidence = probabilities[0][predicted_class].item()
            
            label = label_map.get(predicted_class, "neutral")
            
            # Calculate score (-1 to 1)
            if label == "positive":
                score = confidence
            elif label == "negative":
                score = -confidence
            else:
                score = 0.0
            
            return label, score, confidence
            
        except Exception as e:
            logger.error(f"Sentiment prediction failed: {e}")
            return self._rule_based_sentiment(text, language)
    
    def _rule_based_sentiment(self, text: str, language: str) -> Tuple[str, float, float]:
        """Fallback rule-based sentiment analysis."""
        text = text.lower()
        
        # Arabic positive/negative words
        ar_positive = [
            "ممتاز", "رائع", "جيد", "جميل", "حلو", "عظيم", "فاخر", "مبهج",
            "سعيد", "راضي", "ممتازة", "جيدة", "جميلة", "ممتازين", "ممتازون",
            "perfect", "excellent", "great", "good", "amazing", "wonderful",
            "love", "like", "best", "awesome", "fantastic", "happy"
        ]
        
        ar_negative = [
            "سيء", "رديء", "مؤسف", "مزعج", "فظيع", "مخيب", "ممل", "ثقيل",
            "غاضب", "محبط", "سيئة", "رديئة", "سيئين", "سيئون", "كره",
            "bad", "terrible", "awful", "horrible", "worst", "hate", "dislike",
            "disappointed", "angry", "frustrated", "poor", "waste"
        ]
        
        pos_count = sum(1 for word in ar_positive if word in text)
        neg_count = sum(1 for word in ar_negative if word in text)
        
        if pos_count > neg_count:
            return "positive", min(0.5 + (pos_count - neg_count) * 0.1, 1.0), 0.7
        elif neg_count > pos_count:
            return "negative", max(-0.5 - (neg_count - pos_count) * 0.1, -1.0), 0.7
        else:
            return "neutral", 0.0, 0.5
    
    async def process_batch(
        self,
        df: pd.DataFrame,
        text_column: str = "review_text",
        language: Optional[str] = "auto",
        batch_size: int = 32,
    ) -> Dict[str, Any]:
        """Process a batch of reviews."""
        logger.info(f"Processing {len(df)} reviews...")
        
        if text_column not in df.columns:
            raise ValueError(f"Text column '{text_column}' not found in data")
        
        # Filter valid texts
        df = df[df[text_column].notna()].copy()
        df[text_column] = df[text_column].astype(str)
        df = df[df[text_column].str.len() >= 3]
        
        if len(df) == 0:
            raise ValueError("No valid reviews found")
        
        # Detect languages
        if language == "auto":
            df["language"] = df[text_column].apply(self.detect_language)
        else:
            df["language"] = language
        
        # Preprocess texts
        df["cleaned_text"] = df.apply(
            lambda row: self.preprocessor.preprocess(row[text_column], row["language"]),
            axis=1,
        )
        
        # Analyze sentiments in batches
        results = []
        for i in range(0, len(df), batch_size):
            batch = df.iloc[i:i+batch_size]
            batch_results = await self._analyze_batch(batch)
            results.extend(batch_results)
        
        # Add results to dataframe
        df["sentiment_label"] = [r["label"] for r in results]
        df["sentiment_score"] = [r["score"] for r in results]
        df["confidence"] = [r["confidence"] for r in results]
        
        # Extract topics
        topics = await self._extract_topics(df)
        
        # Assign topics to reviews
        df["topic_id"] = await self._assign_topics(df, topics)
        
        # Generate time series
        time_series = self._generate_time_series(df)
        
        # Generate wordcloud data
        wordcloud_data = self._generate_wordcloud_data(df)
        
        # Generate n-grams
        ngrams = self._generate_ngrams(df)
        
        # Prepare results
        summary = {
            "total": len(df),
            "positive": round((df["sentiment_label"] == "positive").sum() / len(df), 3),
            "neutral": round((df["sentiment_label"] == "neutral").sum() / len(df), 3),
            "negative": round((df["sentiment_label"] == "negative").sum() / len(df), 3),
            "topics_count": len(topics),
            "avg_confidence": round(df["confidence"].mean(), 3),
        }
        
        # Convert reviews to dict
        reviews = []
        for _, row in df.iterrows():
            review = {
                "review_id": row.get("review_id", str(_)),
                "original_text": row[text_column],
                "cleaned_text": row["cleaned_text"],
                "language": row["language"],
                "sentiment_label": row["sentiment_label"],
                "sentiment_score": round(row["sentiment_score"], 3),
                "confidence": round(row["confidence"], 3),
                "topic_id": row["topic_id"],
                "product_id": row.get("product_id"),
                "user_id": row.get("user_id"),
                "review_date": row.get("review_date"),
                "rating": row.get("rating"),
                "source": row.get("source"),
            }
            reviews.append(review)
        
        return {
            "summary": summary,
            "reviews": reviews,
            "topics": topics,
            "time_series": time_series,
            "wordcloud_data": wordcloud_data,
            "ngrams": ngrams,
        }
    
    async def _analyze_batch(self, batch: pd.DataFrame) -> List[Dict]:
        """Analyze a batch of texts."""
        results = []
        for _, row in batch.iterrows():
            label, score, confidence = await self._predict_sentiment(
                row["cleaned_text"],
                row["language"],
            )
            results.append({
                "label": label,
                "score": score,
                "confidence": confidence,
            })
        return results
    
    async def _extract_topics(self, df: pd.DataFrame) -> List[Dict]:
        """Extract topics from reviews."""
        try:
            from bertopic import BERTopic
            from umap import UMAP
            from hdbscan import HDBSCAN
            
            texts = df["cleaned_text"].tolist()
            
            if len(texts) < 10:
                # Not enough data for topic modeling
                return []
            
            # Generate embeddings
            embeddings = self.embedding_model.encode(texts, show_progress_bar=False)
            
            # Configure UMAP for clustering
            umap_model = UMAP(
                n_neighbors=15,
                n_components=5,
                min_dist=0.0,
                metric="cosine",
                random_state=42,
            )
            
            # Configure HDBSCAN
            hdbscan_model = HDBSCAN(
                min_cluster_size=5,
                metric="euclidean",
                cluster_selection_method="eom",
                prediction_data=True,
            )
            
            # Create topic model
            topic_model = BERTopic(
                umap_model=umap_model,
                hdbscan_model=hdbscan_model,
                embedding_model=self.embedding_model,
                verbose=False,
                calculate_probabilities=True,
            )
            
            # Fit model
            topics, probs = topic_model.fit_transform(texts, embeddings)
            
            # Get topic info
            topic_info = topic_model.get_topic_info()
            
            # Format results
            results = []
            for topic_id in topic_info["Topic"]:
                if topic_id == -1:  # Skip outlier topic
                    continue
                
                topic_words = topic_model.get_topic(topic_id)
                if topic_words:
                    keywords = [word for word, _ in topic_words[:settings.TOPIC_WORDS_COUNT]]
                    
                    # Get representative texts
                    topic_docs = [texts[i] for i, t in enumerate(topics) if t == topic_id][:3]
                    
                    count = (np.array(topics) == topic_id).sum()
                    percentage = round(count / len(topics), 3)
                    
                    results.append({
                        "topic_id": int(topic_id),
                        "name": keywords[0] if keywords else f"Topic {topic_id}",
                        "keywords": keywords,
                        "count": int(count),
                        "percentage": percentage,
                        "representative_texts": topic_docs,
                    })
            
            # Sort by count
            results.sort(key=lambda x: x["count"], reverse=True)
            
            # Store topic model for later use
            self.topic_model = topic_model
            
            return results
            
        except Exception as e:
            logger.error(f"Topic extraction failed: {e}")
            return []
    
    async def _assign_topics(self, df: pd.DataFrame, topics: List[Dict]) -> List[int]:
        """Assign topics to reviews."""
        if not topics or self.topic_model is None:
            return [-1] * len(df)
        
        texts = df["cleaned_text"].tolist()
        topics_assigned, _ = self.topic_model.transform(texts)
        
        return [int(t) for t in topics_assigned]
    
    def _generate_time_series(self, df: pd.DataFrame) -> List[Dict]:
        """Generate time series data."""
        if "review_date" not in df.columns or df["review_date"].isna().all():
            return []
        
        try:
            df["date"] = pd.to_datetime(df["review_date"]).dt.date
            
            daily = df.groupby(["date", "sentiment_label"]).size().unstack(fill_value=0)
            
            # Ensure all columns exist
            for col in ["positive", "neutral", "negative"]:
                if col not in daily.columns:
                    daily[col] = 0
            
            daily["total"] = daily.sum(axis=1)
            daily = daily.reset_index()
            
            return [
                {
                    "date": str(row["date"]),
                    "positive": int(row["positive"]),
                    "neutral": int(row["neutral"]),
                    "negative": int(row["negative"]),
                    "total": int(row["total"]),
                }
                for _, row in daily.iterrows()
            ]
        except Exception as e:
            logger.error(f"Time series generation failed: {e}")
            return []
    
    def _generate_wordcloud_data(self, df: pd.DataFrame) -> Dict[str, int]:
        """Generate word frequency data for wordcloud."""
        all_text = " ".join(df["cleaned_text"].tolist())
        words = all_text.split()
        
        # Filter short words
        words = [w for w in words if len(w) > 2]
        
        word_freq = Counter(words)
        
        # Return top 100 words
        return dict(word_freq.most_common(100))
    
    def _generate_ngrams(self, df: pd.DataFrame) -> Dict[str, List[Dict]]:
        """Generate n-grams analysis."""
        from collections import Counter
        
        all_text = " ".join(df["cleaned_text"].tolist())
        words = all_text.split()
        
        # Bigrams
        bigrams = [f"{words[i]} {words[i+1]}" for i in range(len(words)-1)]
        bigram_freq = Counter(bigrams)
        
        # Trigrams
        trigrams = [f"{words[i]} {words[i+1]} {words[i+2]}" for i in range(len(words)-2)]
        trigram_freq = Counter(trigrams)
        
        return {
            "bigrams": [{"text": k, "value": v} for k, v in bigram_freq.most_common(20)],
            "trigrams": [{"text": k, "value": v} for k, v in trigram_freq.most_common(20)],
        }


# Global instance
nlp_service = NLPService()
