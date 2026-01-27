"""File handling service."""
import io
import json
import logging
from typing import Dict, List, Any

import chardet
import pandas as pd
from PyPDF2 import PdfReader

from app.models.schemas import AnalysisConfig

logger = logging.getLogger(__name__)


class FileService:
    """Service for handling file uploads and reading."""
    
    async def read_file(
        self,
        file_path: str,
        config: AnalysisConfig,
    ) -> pd.DataFrame:
        """Read file and return DataFrame."""
        import os
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == ".csv":
            return await self._read_csv(file_path, config)
        elif ext == ".json":
            return await self._read_json(file_path, config)
        elif ext in [".xlsx", ".xls"]:
            return await self._read_excel(file_path, config)
        elif ext == ".pdf":
            return await self._read_pdf(file_path, config)
        elif ext == ".docx":
            return await self._read_docx(file_path, config)
        elif ext == ".txt":
            return await self._read_txt(file_path, config)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
    
    async def _read_csv(self, file_path: str, config: AnalysisConfig) -> pd.DataFrame:
        """Read CSV file with encoding detection."""
        # Detect encoding
        with open(file_path, "rb") as f:
            raw_data = f.read()
            result = chardet.detect(raw_data)
            encoding = result["encoding"] or "utf-8"
        
        # Read CSV
        df = pd.read_csv(file_path, encoding=encoding)
        
        # Standardize column names
        df.columns = df.columns.str.strip().str.lower()
        
        # Auto-detect text column if not specified
        if not config.text_column:
            text_columns = [c for c in df.columns if any(
                keyword in c for keyword in ["text", "review", "comment", "feedback", "content", "message"]
            )]
            if text_columns:
                df.rename(columns={text_columns[0]: "review_text"}, inplace=True)
        else:
            # Rename configured column to standard name
            if config.text_column.lower() in df.columns:
                df.rename(columns={config.text_column.lower(): "review_text"}, inplace=True)
        
        # Standardize other common columns
        column_mapping = {}
        for col in df.columns:
            col_lower = col.lower()
            if any(k in col_lower for k in ["id", "review_id"]):
                column_mapping[col] = "review_id"
            elif any(k in col_lower for k in ["product", "item", "sku"]):
                column_mapping[col] = "product_id"
            elif any(k in col_lower for k in ["user", "customer", "author"]):
                column_mapping[col] = "user_id"
            elif any(k in col_lower for k in ["date", "time", "created"]):
                column_mapping[col] = "review_date"
            elif any(k in col_lower for k in ["rating", "stars", "score"]):
                column_mapping[col] = "rating"
            elif any(k in col_lower for k in ["source", "platform", "channel"]):
                column_mapping[col] = "source"
        
        df.rename(columns=column_mapping, inplace=True)
        
        return df
    
    async def _read_json(self, file_path: str, config: AnalysisConfig) -> pd.DataFrame:
        """Read JSON file."""
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        # Handle different JSON structures
        if isinstance(data, list):
            df = pd.DataFrame(data)
        elif isinstance(data, dict):
            # Try to find array in dict
            for key, value in data.items():
                if isinstance(value, list):
                    df = pd.DataFrame(value)
                    break
            else:
                df = pd.DataFrame([data])
        else:
            raise ValueError("Invalid JSON structure")
        
        # Standardize columns like CSV
        df.columns = df.columns.str.strip().str.lower()
        
        if not config.text_column:
            text_columns = [c for c in df.columns if "text" in c or "review" in c]
            if text_columns:
                df.rename(columns={text_columns[0]: "review_text"}, inplace=True)
        
        return df
    
    async def _read_excel(self, file_path: str, config: AnalysisConfig) -> pd.DataFrame:
        """Read Excel file."""
        df = pd.read_excel(file_path)
        df.columns = df.columns.str.strip().str.lower()
        
        if not config.text_column:
            text_columns = [c for c in df.columns if "text" in c or "review" in c]
            if text_columns:
                df.rename(columns={text_columns[0]: "review_text"}, inplace=True)
        
        return df
    
    async def _read_pdf(self, file_path: str, config: AnalysisConfig) -> pd.DataFrame:
        """Read PDF file and extract text."""
        reader = PdfReader(file_path)
        texts = []
        
        for page in reader.pages:
            text = page.extract_text()
            if text.strip():
                # Split by lines and create records
                lines = [l.strip() for l in text.split("\n") if l.strip()]
                for line in lines:
                    texts.append({"review_text": line})
        
        return pd.DataFrame(texts)
    
    async def _read_docx(self, file_path: str, config: AnalysisConfig) -> pd.DataFrame:
        """Read Word document."""
        from docx import Document
        
        doc = Document(file_path)
        texts = []
        
        for para in doc.paragraphs:
            if para.text.strip():
                texts.append({"review_text": para.text.strip()})
        
        return pd.DataFrame(texts)
    
    async def _read_txt(self, file_path: str, config: AnalysisConfig) -> pd.DataFrame:
        """Read plain text file."""
        with open(file_path, "r", encoding="utf-8") as f:
            lines = [l.strip() for l in f.readlines() if l.strip()]
        
        return pd.DataFrame({"review_text": lines})
    
    async def get_preview(
        self,
        content: bytes,
        filename: str,
        sample_size: int = 5,
    ) -> Dict[str, Any]:
        """Get preview of file contents."""
        import os
        ext = os.path.splitext(filename)[1].lower()
        
        # Save to temporary file
        temp_path = f"/tmp/preview_{filename}"
        with open(temp_path, "wb") as f:
            f.write(content)
        
        try:
            # Read file
            config = AnalysisConfig()
            df = await self.read_file(temp_path, config)
            
            # Get sample
            sample = df.head(sample_size).to_dict("records")
            
            # Column stats
            column_stats = {}
            for col in df.columns:
                non_null = df[col].notna().sum()
                column_stats[col] = {
                    "dtype": str(df[col].dtype),
                    "non_null": int(non_null),
                    "null_percent": round((1 - non_null / len(df)) * 100, 2),
                    "sample_values": df[col].dropna().head(3).tolist(),
                }
            
            return {
                "total_rows": len(df),
                "columns": df.columns.tolist(),
                "sample_rows": sample,
                "column_stats": column_stats,
            }
            
        finally:
            # Cleanup
            if os.path.exists(temp_path):
                os.remove(temp_path)


# Global instance
file_service = FileService()
