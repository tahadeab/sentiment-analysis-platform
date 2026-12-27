![Project banner](docs/banner.svg)

# 🎯 Sentiment & Topic Analysis Dashboard

[![Frontend CI](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/frontend-ci.yml/badge.svg)](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/frontend-ci.yml)
[![Backend CI](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/backend-ci.yml/badge.svg)](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/backend-ci.yml)
[![CodeQL](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/codeql.yml/badge.svg)](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/codeql.yml)

[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](Dockerfile)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/tahadeab/sentiment-analysis-platform/releases)

> **In 30 seconds:** upload or stream Arabic/English customer reviews and get sentiment classification, BERTopic topics, keyword extraction, time-series trends and charts (FastAPI · React · Transformers · BERTopic). **Run it:** `cp .env.example .env`, then start the backend and frontend as shown in Quick Start.

A powerful, interactive dashboard for sentiment analysis and topic modeling on customer reviews. Built with **FastAPI**, **React**, **Transformers**, and **BERTopic**.

## ✨ Features

### 🔍 Analysis Capabilities
- **Sentiment Classification** - Positive / Neutral / Negative with confidence scores
- **Topic Extraction** - Automatic topic discovery using BERTopic
- **Multi-language Support** - Arabic and English text processing
- **Time Series Analysis** - Track sentiment trends over time
- **Keyword Extraction** - Identify important terms and phrases

### 📊 Visualizations
- Interactive sentiment distribution charts
- Topic prevalence bar charts
- Time series trend analysis
- Word clouds
- N-gram analysis

### 📁 File Support
- CSV, JSON, Excel (XLSX/XLS)
- PDF documents
- Word documents (DOCX)
- Plain text files

### 🚀 Deployment
- **Docker** - Full containerization with docker-compose
- **CI/CD** - GitHub Actions for automated testing and deployment
- **API** - RESTful API with OpenAPI/Swagger documentation

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/tahadeab/sentiment-analysis-platform.git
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

## 📖 Usage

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

## 🏗️ Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Frontend      │────▶│   Backend API   │────▶│   NLP Pipeline  │
│   (React)       │     │   (FastAPI)     │     │   (Transformers)│
└─────────────────┘     └─────────────────┘     └─────────────────┘
                               │
                               ▼
                        ┌─────────────────┐
                        │   Database      │
                        │   (SQLite/PG)   │
                        └─────────────────┘
```

## 🛠️ Tech Stack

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

## 📁 Project Structure

```
sentiment-analysis-dashboard/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Config & database
│   │   ├── models/         # Database models
│   │   ├── services/       # Business logic
│   │   └── utils/          # Utilities
│   ├── tests/              # Unit tests
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── hooks/         # Custom hooks
│   │   ├── services/      # API services
│   │   └── types/         # TypeScript types
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
├── .env.example
└── README.md
```

## 🔧 Configuration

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

## 🧪 Testing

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

## 📊 Sample Data

Example CSV format:
```csv
review_id,product_id,user_id,review_text,review_date,rating,source
123,SKU-556,usr_98,"الخدمة كانت ممتازة ومرتّبة، سرعة في التوصيل",2025-01-12,5,website
124,SKU-557,usr_99,"The product quality is amazing!",2025-01-13,5,app
```

## 🚢 Deployment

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

## 🤝 Contributing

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

## 📝 API Documentation

Full API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

## 🔒 Security

- File upload validation (type, size)
- SQL injection protection via SQLAlchemy
- XSS protection via React
- Rate limiting on API endpoints
- Input sanitization

## 🗺️ Roadmap

- [ ] Active learning feedback loop
- [ ] Additional language support (French, Spanish)
- [ ] Model versioning and A/B testing
- [ ] Advanced search with embeddings
- [ ] Real-time streaming analysis
- [ ] Multi-tenant support

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## 🙏 Acknowledgments

- [Hugging Face](https://huggingface.co) for transformer models
- [BERTopic](https://github.com/MaartenGr/BERTopic) for topic modeling
- [shadcn/ui](https://ui.shadcn.com) for UI components

## 📧 Contact

For questions or support:
- Email: your.email@example.com
- GitHub Issues: [Create an issue](https://github.com/yourusername/sentiment-analysis-dashboard/issues)

---

**⭐ Star this repository if you find it helpful!**
