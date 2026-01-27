"""Text preprocessing utilities."""
import html
import logging
import re
import string
from typing import List, Set

import emoji
import nltk
from nltk.corpus import stopwords

logger = logging.getLogger(__name__)

# Download NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)


class TextPreprocessor:
    """Text preprocessor for Arabic and English text."""
    
    def __init__(self):
        self.arabic_stopwords: Set[str] = set()
        self.english_stopwords: Set[str] = set(stopwords.words('english'))
        self._init_arabic_stopwords()
    
    def _init_arabic_stopwords(self):
        """Initialize Arabic stopwords."""
        arabic_stops = [
            "في", "من", "إلى", "على", "هذا", "هذه", "التي", "الذي", "و", "أو",
            "هو", "هي", "نحن", "أنا", "أنت", "هم", "هن", "كان", "يكون", "كانت",
            "أن", "إن", "لا", "لم", "ما", "عن", "قد", "كل", "بعد", "قبل",
            "بين", "فوق", "تحت", "أيضا", "كذلك", "ثم", "لكن", "لذلك", "لأن",
            "التى", "اللذي", "اللذين", "اللواتي", "اللاتي", "اللائي", "كما",
            "ذلك", "التي", "الذين", "و", "أو", "ثم", "لا", "لم", "لن",
            "أن", "إن", "ما", "لما", "كما", "لكن", "لذلك", "لأن", "إذا",
            "حتى", "عند", "عندما", "قبل", "بعد", "منذ", "حين", "أثناء",
        ]
        self.arabic_stopwords = set(arabic_stops)
    
    def preprocess(self, text: str, language: str = "auto") -> str:
        """Preprocess text."""
        if not text:
            return ""
        
        # Decode HTML entities
        text = html.unescape(text)
        
        # Remove URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        
        # Remove email addresses
        text = re.sub(r'\S+@\S+', '', text)
        
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        
        # Remove emojis
        text = emoji.replace_emoji(text, '')
        
        if language == "ar":
            text = self._preprocess_arabic(text)
        else:
            text = self._preprocess_english(text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text.strip()
    
    def _preprocess_arabic(self, text: str) -> str:
        """Preprocess Arabic text."""
        # Normalize Arabic characters
        text = self._normalize_arabic(text)
        
        # Remove diacritics (tashkeel)
        text = re.sub(r'[\u064B-\u065F\u0670\u0640]', '', text)
        
        # Remove Arabic punctuation
        arabic_punct = ''.join(['،', '؛', '؟', '«', '»', '٬', '٫', '٪'])
        text = text.translate(str.maketrans('', '', arabic_punct))
        
        # Remove Latin punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        # Remove numbers
        text = re.sub(r'[0-9٠-٩]+', '', text)
        
        # Remove stopwords
        words = text.split()
        words = [w for w in words if w not in self.arabic_stopwords and len(w) > 1]
        
        return ' '.join(words)
    
    def _preprocess_english(self, text: str) -> str:
        """Preprocess English text."""
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        
        # Remove numbers
        text = re.sub(r'\d+', '', text)
        
        # Remove stopwords
        words = text.split()
        words = [w for w in words if w not in self.english_stopwords and len(w) > 2]
        
        return ' '.join(words)
    
    def _normalize_arabic(self, text: str) -> str:
        """Normalize Arabic characters."""
        # Remove tatweel (kashida)
        text = text.replace('ـ', '')
        
        # Normalize alef variants
        text = re.sub('[إأآا]', 'ا', text)
        
        # Normalize alef maksura
        text = text.replace('ى', 'ي')
        
        # Normalize ta marbuta
        text = text.replace('ة', 'ه')
        
        # Normalize hamza
        text = re.sub('[ؤئ]', 'ء', text)
        
        return text
    
    def extract_keywords(self, text: str, language: str, top_n: int = 10) -> List[str]:
        """Extract keywords from text."""
        if not text:
            return []
        
        words = text.split()
        
        # Filter by length
        words = [w for w in words if len(w) > 2]
        
        # Count frequency
        from collections import Counter
        freq = Counter(words)
        
        # Return top keywords
        return [word for word, count in freq.most_common(top_n)]
    
    def remove_repeated_chars(self, text: str) -> str:
        """Remove repeated characters (e.g., 'جداااا' -> 'جدا')."""
        return re.sub(r'(.)\1{2,}', r'\1\1', text)
    
    def fix_hamza(self, text: str) -> str:
        """Fix hamza placement in Arabic text."""
        # Replace incorrect hamza forms
        text = text.replace('أ', 'ا')
        text = text.replace('إ', 'ا')
        text = text.replace('آ', 'ا')
        return text


# Global instance
text_preprocessor = TextPreprocessor()
