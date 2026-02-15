# Production Blog Platform - README

A production-grade blog management platform built with FastAPI, React, and PostgreSQL following clean architecture principles.

## 🚀 Features

- **Backend**: FastAPI + async SQLAlchemy + PostgreSQL
- **Frontend**: React + TypeScript + Material UI + Zustand
- **Authentication**: JWT with access/refresh tokens
- **Storage**: AWS S3 integration for images
- **Testing**: Comprehensive test suite (90%+ coverage)
- **Architecture**: Clean architecture with SSOT principles
- **UX**: 3-click navigation rule enforcement

## 📋 Prerequisites

- Python 3.10+
- Node.js 18+
- PostgreSQL 15+
- AWS S3 bucket (for production)

## 🛠️ Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env with your configuration
# - DATABASE_URL
# - SECRET_KEY
# - AWS credentials

# Run tests
pytest -v --cov=app

# Start server
uvicorn app.main:app --reload --port 8000
```

## 🎨 Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Copy environment file
cp .env.example .env

# Start development server
npm run dev

# Build for production
npm run build
```

## 📡 API Endpoints

### Authentication
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/refresh` - Refresh token
- `GET /api/v1/auth/me` - Get current user

### Blogs
- `GET /api/v1/blogs` - List blogs
- `POST /api/v1/blogs` - Create blog
- `GET /api/v1/blogs/{id}` - Get blog
- `PUT /api/v1/blogs/{id}` - Update blog
- `DELETE /api/v1/blogs/{id}` - Delete blog
- `POST /api/v1/blogs/{id}/publish` - Publish blog
- `POST /api/v1/blogs/{id}/unpublish` - Unpublish blog

### Media
- `POST /api/v1/media/upload` - Upload image
- `DELETE /api/v1/media/delete` - Delete image

## 🧪 Testing

Backend tests include:
- Authentication flow tests
- CRUD operations with audit logging
- Transaction rollback verification
- S3 integration tests (mocked)

```bash
cd backend
pytest -v --cov=app --cov-report=html
```

## 📁 Project Structure

```
backend/
├── app/
│   ├── api/v1/          # API routes
│   ├── core/            # Security, exceptions
│   ├── models/          # Database models
│   ├── repositories/    # Data access
│   ├── schemas/         # Pydantic schemas
│   └── services/        # Business logic
└── tests/               # Test suite

frontend/
├── src/
│   ├── components/      # Reusable components
│   ├── core/            # Theme, constants, API
│   ├── features/        # Feature modules
│   ├── pages/           # Page components
│   └── types/           # TypeScript types
```

## 🔐 Security

- Bcrypt password hashing
- JWT authentication (access + refresh tokens)
- SQL injection protection (SQLAlchemy ORM)
- CORS configuration
- Input validation (Pydantic v2)
- Comprehensive audit logging

## 🎯 Architecture Principles

- **Clean Architecture**: Layered separation (Models → Repositories → Services → API)
- **SSOT**: Single Source of Truth for theme, constants, API routes
- **Test-Driven**: High test coverage with automated tests
- **Type Safety**: TypeScript (frontend) + Pydantic (backend)
- **Atomic Transactions**: All writes with audit logs in single transaction

## 📖 Documentation

See [walkthrough.md](file:///Users/pujan/.gemini/antigravity/brain/65656a0c-1e26-47ab-ab62-aef7efeb5bc6/walkthrough.md) for detailed implementation documentation.

## 📝 License

MIT
