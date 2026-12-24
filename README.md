![Project banner](docs/banner.svg)

# ╬ô├½├¡Γò₧├åΓö£├ñΓö¼Γòù Sentiment & Topic Analysis Dashboard

[![Frontend CI](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/frontend-ci.yml/badge.svg)](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/frontend-ci.yml)

[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](Dockerfile)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/tahadeab/sentiment-analysis-platform/releases)

A powerful, interactive dashboard for sentiment analysis and topic modeling on customer reviews. Built with **FastAPI**, **React**, **Transformers**, and **BERTopic**.

## Γò¼├┤Γö¼├║Γö¼ΓöÉ Features

### ╬ô├½├¡Γò₧├åΓö£ΓòóΓö£┬╝ Analysis Capabilities
- **Sentiment Classification** - Positive / Neutral / Negative with confidence scores
- **Topic Extraction** - Automatic topic discovery using BERTopic
- **Multi-language Support** - Arabic and English text processing
- **Time Series Analysis** - Track sentiment trends over time
- **Keyword Extraction** - Identify important terms and phrases

### ╬ô├½├¡Γò₧├åΓö£ΓöñΓö£┬┐ Visualizations
- Interactive sentiment distribution charts
- Topic prevalence bar charts
- Time series trend analysis
- Word clouds
- N-gram analysis

### ╬ô├½├¡Γò₧├åΓö£ΓöñΓö£Γò¥ File Support
- CSV, JSON, Excel (XLSX/XLS)
- PDF documents
- Word documents (DOCX)
- Plain text files

### ╬ô├½├¡Γò₧├åΓö£┬úΓö£├º Deployment
- **Docker** - Full containerization with docker-compose
- **CI/CD** - GitHub Actions for automated testing and deployment
- **API** - RESTful API with OpenAPI/Swagger documentation

## ╬ô├½├¡Γò₧├åΓö£┬úΓö£├º Quick Start

### Prerequisites
- Docker & Docker Compose
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/tahadeab/sentiment-analysis-dashboard.git
cd sentiment-analysis-dashboard

# Copy environment file
cp .env.example .env

# Start services
docker-compose up --build
```

### Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## ╬ô├½├¡Γò₧├åΓö£ΓöñΓö£Γòù Usage

### Web Interface

1. **Upload File**: Drag & drop your review data file (CSV, JSON, Excel, etc.)
2. **Configure**: Select text column, language, and analysis options
3. **Analyze**: Wait for processing (progress shown in real-time)
4. **Explore**: View dashboards, charts, and detailed results
5. **Export**: Download reports as PDF or CSV

### Single Text Analysis
Use the "Single Text" tab to quickly analyze individual reviews or comments.

### API Usage

```bash
# Upload file for analysis
curl -X POST "http://localhost:8000/api/v1/upload" \
  -H "accept: application/json" \
  -F "file=@reviews.csv" \
  -F 'config={"text_column":"review_text","language":"auto"}'

# Check job status
curl "http://localhost:8000/api/v1/jobs/{job_id}/status"

# Get results
curl "http://localhost:8000/api/v1/jobs/{job_id}/result"

# Analyze single text
curl -X POST "http://localhost:8000/api/v1/analyze" \
  -H "Content-Type: application/json" \
  -d '{"text":"This product is amazing!","language":"auto"}'
```

## ╬ô├½├¡Γò₧├åΓö£├áΓö£Γòú╬ô├¬ΓîÉ╬ô├▓├▓Γö£├á Architecture

```
Γò¼├┤Γö£ΓòóΓö£┬½Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├½     Γò¼├┤Γö£ΓòóΓö£┬½Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├½     Γò¼├┤Γö£ΓòóΓö£┬½Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├½
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Frontend      Γò¼├┤Γö£ΓòóΓö£ΓîÉΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£Γòù╬ô├▓├│Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Backend API   Γò¼├┤Γö£ΓòóΓö£ΓîÉΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£Γòù╬ô├▓├│Γò¼├┤Γö£ΓòóΓö£ΓîÉ   NLP Pipeline  Γò¼├┤Γö£ΓòóΓö£ΓîÉ
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   (React)       Γò¼├┤Γö£ΓòóΓö£ΓîÉ     Γò¼├┤Γö£ΓòóΓö£ΓîÉ   (FastAPI)     Γò¼├┤Γö£ΓòóΓö£ΓîÉ     Γò¼├┤Γö£ΓòóΓö£ΓîÉ   (Transformers)Γò¼├┤Γö£ΓòóΓö£ΓîÉ
Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£ΓöÉ     Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£ΓöÉ     Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£ΓöÉ
                               Γò¼├┤Γö£ΓòóΓö£ΓîÉ
                               Γò¼├┤Γö£Γòù╬ô├▓┬Ñ
                        Γò¼├┤Γö£ΓòóΓö£┬½Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├½
                        Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Database      Γò¼├┤Γö£ΓòóΓö£ΓîÉ
                        Γò¼├┤Γö£ΓòóΓö£ΓîÉ   (SQLite/PG)   Γò¼├┤Γö£ΓòóΓö£ΓîÉ
                        Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£ΓöÉ
```

## ╬ô├½├¡Γò₧├åΓö¼├│Γö£├¡╬ô├¬ΓîÉ╬ô├▓├▓Γö£├á Tech Stack

### Backend
- **FastAPI** - Modern, fast web framework
- **SQLAlchemy** - Async ORM for database operations
- **Transformers** (Hugging Face) - Pre-trained NLP models
- **BERTopic** - Topic modeling
- **Sentence-Transformers** - Text embeddings

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI components
- **Recharts** - Data visualization

### Infrastructure
- **Docker** - Containerization
- **GitHub Actions** - CI/CD pipeline
- **Redis** - Caching & task queue

## ╬ô├½├¡Γò₧├åΓö£ΓöñΓö£Γò¥ Project Structure

```
sentiment-analysis-dashboard/
Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º backend/                 # FastAPI backend
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º app/
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º api/            # API routes
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º core/           # Config & database
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º models/         # Database models
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º services/       # Business logic
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º utils/          # Utilities
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º tests/              # Unit tests
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º Dockerfile
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º requirements.txt
Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º frontend/               # React frontend
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º src/
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º components/    # React components
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º hooks/         # Custom hooks
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º services/      # API services
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º types/         # TypeScript types
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º Dockerfile
Γò¼├┤Γö£ΓòóΓö£ΓîÉ   Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º package.json
Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º docker-compose.yml
Γò¼├┤Γö£ΓòóΓö¼├║Γò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º .env.example
Γò¼├┤Γö£ΓòóΓö£ΓòóΓò¼├┤Γö£ΓòóΓö£├ºΓò¼├┤Γö£ΓòóΓö£├º README.md
```

## ╬ô├½├¡Γò₧├åΓö£ΓòóΓö¼Γòæ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DEBUG` | Enable debug mode | `false` |
| `DATABASE_URL` | Database connection | `sqlite+aiosqlite:///data/app.db` |
| `REDIS_URL` | Redis connection | `redis://localhost:6379/0` |
| `MAX_UPLOAD_SIZE_MB` | Max file upload size | `50` |
| `BATCH_SIZE` | Processing batch size | `32` |

### Analysis Options

```json
{
  "text_column": "review_text",
  "language": "auto",
  "min_length": 3,
  "remove_stopwords": true,
  "normalize_arabic": true,
  "extract_topics": true,
  "num_topics": 5
}
```

## ╬ô├½├¡Γò₧├åΓö¼ΓòæΓö¼┬╝ Testing

### Backend Tests
```bash
cd backend
pip install -r requirements.txt
pip install pytest pytest-cov
pytest tests/ -v --cov=app
```

### Frontend Tests
```bash
cd frontend
npm install
npm run test
```

### E2E Tests
```bash
cd tests
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

## ╬ô├½├¡Γò₧├åΓö£ΓöñΓö£┬┐ Sample Data

Example CSV format:
```csv
review_id,product_id,user_id,review_text,review_date,rating,source
123,SKU-556,usr_98,"╬ô├▓┬¼Γö¼Γòæ╬ô├╢├┐Γö£├▒╬ô├▓┬¼Γö¼┬╜╬ô├▓┬¼Γö¼Γòù╬ô├╢├┐Γö£├í╬ô├▓┬¼╬ô├«├ë ╬ô├╢├┐Γö£├│╬ô├▓┬¼Γö¼Γòæ╬ô├╢├┐Γö£├æ╬ô├▓┬¼Γö¼┬╝ ╬ô├╢├┐Γö£├í╬ô├╢├┐Γö£├í╬ô├▓┬¼Γö¼┬╝╬ô├▓┬¼Γö¼Γòæ╬ô├▓┬¼╬ô├╗├┤╬ô├▓┬¼╬ô├«├ë ╬ô├╢├┐Γö£┬¼╬ô├╢├┐Γö£├í╬ô├▓┬¼╬ô├╗├å╬ô├▓┬¼Γö¼┬╝╬ô├╢├┐Γö£┬¬╬ô├▓┬¼Γö¼ΓöÉ╬ô├▓┬¼╬ô├«├ë╬ô├▓┬¼Γö£┬½ ╬ô├▓┬¼╬ô├╢├⌐╬ô├▓┬¼╬ô├╗├å╬ô├▓┬¼╬ô├▓├║╬ô├▓┬¼╬ô├«├ë ╬ô├╢├┐Γö£Γò¥╬ô├╢├┐Γö£┬┐ ╬ô├▓┬¼Γö¼Γòæ╬ô├╢├┐Γö£├▒╬ô├▓┬¼Γö¼┬╝╬ô├╢├┐Γö£┬¼╬ô├▓┬¼╬ô├▓├¡╬ô├╢├┐Γö£┬┐╬ô├╢├┐Γö£├▒",2025-01-12,5,website
124,SKU-557,usr_99,"The product quality is amazing!",2025-01-13,5,app
```

## ╬ô├½├¡Γò₧├åΓö£┬úΓö£Γöé Deployment

### Docker Compose (Production)
```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### Kubernetes
```bash
kubectl apply -f k8s/
```

### Cloud Platforms
- **AWS**: Use ECS or EKS
- **GCP**: Use Cloud Run or GKE
- **Azure**: Use ACI or AKS

## ╬ô├½├¡Γò₧├åΓö£ΓûÆΓö¼├æ Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

## ╬ô├½├¡Γò₧├åΓö£ΓöñΓö¼├æ API Documentation

Full API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

## ╬ô├½├¡Γò₧├åΓö£ΓòóΓö£├Ñ Security

- File upload validation (type, size)
- SQL injection protection via SQLAlchemy
- XSS protection via React
- Rate limiting on API endpoints
- Input sanitization

## ╬ô├½├¡Γò₧├åΓö£Γòú╬ô├▓├ª╬ô├¬ΓîÉ╬ô├▓├▓Γö£├á Roadmap

- [ ] Active learning feedback loop
- [ ] Additional language support (French, Spanish)
- [ ] Model versioning and A/B testing
- [ ] Advanced search with embeddings
- [ ] Real-time streaming analysis
- [ ] Multi-tenant support

## ╬ô├½├¡Γò₧├åΓö£ΓöñΓö£├▒ License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## ╬ô├½├¡Γò₧├åΓö£├╗Γö£├á Acknowledgments

- [Hugging Face](https://huggingface.co) for transformer models
- [BERTopic](https://github.com/MaartenGr/BERTopic) for topic modeling
- [shadcn/ui](https://ui.shadcn.com) for UI components

## ╬ô├½├¡Γò₧├åΓö£ΓöñΓö¼Γòæ Contact

For questions or support:
- Email: your.email@example.com
- GitHub Issues: [Create an issue](https://github.com/yourusername/sentiment-analysis-dashboard/issues)

---

**Γò¼├┤Γö¼├¡Γö£├½ Star this repository if you find it helpful!**