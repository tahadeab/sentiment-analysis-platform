# Γëí╞Æ├ä┬╗ Sentiment & Topic Analysis Dashboard

[![Frontend CI](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/frontend-ci.yml/badge.svg)](https://github.com/tahadeab/sentiment-analysis-platform/actions/workflows/frontend-ci.yml)

[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](Dockerfile)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://github.com/tahadeab/sentiment-analysis-platform/releases)

A powerful, interactive dashboard for sentiment analysis and topic modeling on customer reviews. Built with **FastAPI**, **React**, **Transformers**, and **BERTopic**.

## ╬ô┬ú┬┐ Features

### Γëí╞Æ├╢├¼ Analysis Capabilities
- **Sentiment Classification** - Positive / Neutral / Negative with confidence scores
- **Topic Extraction** - Automatic topic discovery using BERTopic
- **Multi-language Support** - Arabic and English text processing
- **Time Series Analysis** - Track sentiment trends over time
- **Keyword Extraction** - Identify important terms and phrases

### Γëí╞Æ├┤├¿ Visualizations
- Interactive sentiment distribution charts
- Topic prevalence bar charts
- Time series trend analysis
- Word clouds
- N-gram analysis

### Γëí╞Æ├┤├╝ File Support
- CSV, JSON, Excel (XLSX/XLS)
- PDF documents
- Word documents (DOCX)
- Plain text files

### Γëí╞Æ├£├ç Deployment
- **Docker** - Full containerization with docker-compose
- **CI/CD** - GitHub Actions for automated testing and deployment
- **API** - RESTful API with OpenAPI/Swagger documentation

## Γëí╞Æ├£├ç Quick Start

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

## Γëí╞Æ├┤├╗ Usage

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

## Γëí╞Æ├à├╣Γê⌐Γòò├à Architecture

```
╬ô├╢├«╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ë     ╬ô├╢├«╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ë     ╬ô├╢├«╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ë
╬ô├╢├⌐   Frontend      ╬ô├╢├⌐╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╗Γòó╬ô├╢├⌐   Backend API   ╬ô├╢├⌐╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╗Γòó╬ô├╢├⌐   NLP Pipeline  ╬ô├╢├⌐
╬ô├╢├⌐   (React)       ╬ô├╢├⌐     ╬ô├╢├⌐   (FastAPI)     ╬ô├╢├⌐     ╬ô├╢├⌐   (Transformers)╬ô├╢├⌐
╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├┐     ╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├┐     ╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├┐
                               ╬ô├╢├⌐
                               ╬ô├╗Γò¥
                        ╬ô├╢├«╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ë
                        ╬ô├╢├⌐   Database      ╬ô├╢├⌐
                        ╬ô├╢├⌐   (SQLite/PG)   ╬ô├╢├⌐
                        ╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├ç╬ô├╢├┐
```

## Γëí╞Æ┬ó├íΓê⌐Γòò├à Tech Stack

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

## Γëí╞Æ├┤├╝ Project Structure

```
sentiment-analysis-dashboard/
╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç backend/                 # FastAPI backend
╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç app/
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç api/            # API routes
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç core/           # Config & database
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç models/         # Database models
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç services/       # Business logic
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç utils/          # Utilities
╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç tests/              # Unit tests
╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç Dockerfile
╬ô├╢├⌐   ╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç requirements.txt
╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç frontend/               # React frontend
╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç src/
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç components/    # React components
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç hooks/         # Custom hooks
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç services/      # API services
╬ô├╢├⌐   ╬ô├╢├⌐   ╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç types/         # TypeScript types
╬ô├╢├⌐   ╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç Dockerfile
╬ô├╢├⌐   ╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç package.json
╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç docker-compose.yml
╬ô├╢┬ú╬ô├╢├ç╬ô├╢├ç .env.example
╬ô├╢├╢╬ô├╢├ç╬ô├╢├ç README.md
```

## Γëí╞Æ├╢┬║ Configuration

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

## Γëí╞Æ┬║┬¼ Testing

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

## Γëí╞Æ├┤├¿ Sample Data

Example CSV format:
```csv
review_id,product_id,user_id,review_text,review_date,rating,source
123,SKU-556,usr_98,"Γò¬┬║Γöÿ├ñΓò¬┬½Γò¬┬╗Γöÿ├áΓò¬ΓîÉ Γöÿ├óΓò¬┬║Γöÿ├ÑΓò¬┬¼ Γöÿ├áΓöÿ├áΓò¬┬¼Γò¬┬║Γò¬ΓûôΓò¬ΓîÉ Γöÿ├¬Γöÿ├áΓò¬ΓûÆΓò¬┬¼Γöÿ├ªΓò¬┬┐Γò¬ΓîÉΓò¬├« Γò¬ΓöéΓò¬ΓûÆΓò¬ΓòúΓò¬ΓîÉ Γöÿ├╝Γöÿ├¿ Γò¬┬║Γöÿ├ñΓò¬┬¼Γöÿ├¬Γò¬ΓòíΓöÿ├¿Γöÿ├ñ",2025-01-12,5,website
124,SKU-557,usr_99,"The product quality is amazing!",2025-01-13,5,app
```

## Γëí╞Æ├£├│ Deployment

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

## Γëí╞Æ├▒┬Ñ Contributing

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

## Γëí╞Æ├┤┬Ñ API Documentation

Full API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

## Γëí╞Æ├╢├å Security

- File upload validation (type, size)
- SQL injection protection via SQLAlchemy
- XSS protection via React
- Rate limiting on API endpoints
- Input sanitization

## Γëí╞Æ├╣ΓòæΓê⌐Γòò├à Roadmap

- [ ] Active learning feedback loop
- [ ] Additional language support (French, Spanish)
- [ ] Model versioning and A/B testing
- [ ] Advanced search with embeddings
- [ ] Real-time streaming analysis
- [ ] Multi-tenant support

## Γëí╞Æ├┤├ñ License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

## Γëí╞Æ├û├à Acknowledgments

- [Hugging Face](https://huggingface.co) for transformer models
- [BERTopic](https://github.com/MaartenGr/BERTopic) for topic modeling
- [shadcn/ui](https://ui.shadcn.com) for UI components

## Γëí╞Æ├┤┬║ Contact

For questions or support:
- Email: your.email@example.com
- GitHub Issues: [Create an issue](https://github.com/yourusername/sentiment-analysis-dashboard/issues)

---

**╬ô┬í├ë Star this repository if you find it helpful!**