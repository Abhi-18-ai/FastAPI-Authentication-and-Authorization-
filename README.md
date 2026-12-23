# FastAPI Authentication & Authorization System

A secure, scalable, and production-oriented Authentication and Authorization system built using **FastAPI, Python, PostgreSQL, and SQLAlchemy**.

## 1. Project Title

**FastAPI Authentication & Authorization System**

## 2. Project Description

This project aims to develop a secure and production-ready authentication and authorization backend using FastAPI and PostgreSQL.

The system is designed to handle user registration, login, password security, JWT-based authentication, refresh token management, role-based access control (RBAC), and session management.

It follows a modular and scalable backend architecture with separate layers for API routes, business logic, database operations, schemas, and security utilities.

The primary goal is to understand and implement real-world authentication and authorization practices used in modern backend applications.

## 3. Features

### Authentication
- User registration
- Secure password hashing using Argon2id
- User login and logout
- JWT-based access token authentication
- Refresh token rotation
- Refresh token reuse detection
- Password reset
- Email verification

### Authorization
- Role-Based Access Control (RBAC)
- Protected API endpoints
- Role and permission management
- Access control based on user roles

### Security
- Secure password storage
- HTTP-only refresh token cookies
- CSRF protection
- Token expiration and validation
- Brute-force protection
- Rate limiting
- Input validation
- Secure environment variable management

### Session Management
- Multi-device session management
- Current session revocation
- Logout from all devices
- Refresh token tracking

*Note: Features will be marked complete as they are implemented and tested.*

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | API development |
| PostgreSQL | Relational database |
| SQLAlchemy 2.x | ORM |
| Pydantic | Data validation |
| Alembic | Database migrations |
| Argon2id | Password hashing |
| PyJWT | JWT authentication |
| AsyncIO | Asynchronous programming |
| Redis | Caching and rate limiting |
| Pytest | Automated testing |
| Docker | Containerization |

## 5. Project Architecture

The project follows a modular and layered architecture to maintain separation of concerns, scalability, and maintainability.

```text
fastapi-authentication/
│
├── app/
│   ├── main.py
│   │
│   ├── config/
│   │   ├── config.py
│   │   ├── security.py
│   │   ├── exceptions.py
│   │   └── logging.py
│   │
│   ├── database/
│   │   ├── base.py
│   │   ├── session.py
│   │   └── models/
│   │
│   ├── modules/
│   │   ├── auth/
│   │   ├── users/
│   │   ├── roles/
│   │   └── sessions/
│   │
│   ├── middleware/
│   ├── dependencies/
│   └── utils/
│
├── alembic/
├── tests/
│
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

### Architecture Flow

```text
Client
  |
  v
FastAPI Routes
  |
  v
Dependencies & Validation
  |
  v
Controllers / Services
  |
  v
Repositories / Database Layer
  |
  v
SQLAlchemy ORM
  |
  v
PostgreSQL
```

## 6. Installation and Setup

### Prerequisites

- Python 3.11+
- PostgreSQL
- Git
- Virtual environment

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

```bash
cd fastapi-authentication
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Activate on Linux/macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root and configure your database connection and application settings.

### Step 5: Run Database Migrations

```bash
alembic upgrade head
```

### Step 6: Start the FastAPI Server

```bash
uvicorn app.main:app --reload
```

### Step 7: Access API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## 7. Environment Variables

Create a `.env` file:

```env
PROJECT_NAME=FastAPI Authentication
ENVIRONMENT=development
DEBUG=true

DATABASE_URL=postgresql+asyncpg://postgres:YOUR_PASSWORD@localhost:5432/fastapi_auth_db

SECRET_KEY=YOUR_SECRET_KEY
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
```

**Important:**
- Never commit `.env` to GitHub.
- Use strong, randomly generated secrets.
- Keep `.env.example` with placeholder values.
- Configure production secrets separately.

## 8. Database Configuration

The project uses PostgreSQL as its primary relational database.

SQLAlchemy 2.x is used for database interactions, while Alembic manages database schema migrations.

### Initial Database

```sql
CREATE DATABASE fastapi_auth_db;
```

### Database Components

- Users
- Roles
- Permissions
- User roles
- Sessions
- Refresh tokens
- Password reset tokens
- Email verification tokens
- Audit logs

The database schema will be expanded as the project develops.

## 9. API Endpoints

Planned API endpoint structure:

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/auth/register` | Register a new user |
| POST | `/api/v1/auth/login` | Authenticate user |
| POST | `/api/v1/auth/refresh` | Refresh access token |
| POST | `/api/v1/auth/logout` | Logout current session |
| POST | `/api/v1/auth/logout-all` | Logout all sessions |
| GET | `/api/v1/users/me` | Get current user |
| PATCH | `/api/v1/users/me` | Update user profile |
| POST | `/api/v1/auth/forgot-password` | Request password reset |
| POST | `/api/v1/auth/reset-password` | Reset password |
| POST | `/api/v1/auth/verify-email` | Verify email address |

*Endpoints are planned and will be updated as they are implemented.*

## 10. Authentication Flow

### Registration Flow

```text
Client
  |
  v
Registration Request
  |
  v
Input Validation
  |
  v
Check Existing User
  |
  v
Hash Password (Argon2id)
  |
  v
Save User in PostgreSQL
  |
  v
Registration Response
```

### Login Flow

```text
Client
  |
  v
Login Request
  |
  v
Validate Credentials
  |
  v
Verify Password
  |
  v
Generate Access Token
  |
  v
Generate Refresh Token
  |
  v
Store Hashed Refresh Token
  |
  v
Return Access Token
```

### Token Strategy

- Access Token: Short-lived JWT.
- Refresh Token: Secure, opaque token.
- Refresh Token Storage: SHA-256 hash in PostgreSQL.
- Refresh Token Rotation: New refresh token issued when the existing token is used.
- Reuse Detection: Detects attempts to reuse revoked refresh tokens.

## 11. Screenshots

Screenshots will be added as the project develops.

Planned screenshots:

- Swagger UI API documentation
- User registration API
- User login API
- JWT authentication
- Protected API endpoint
- PostgreSQL database tables
- API validation responses

## 12. Future Improvements

- OAuth2 and OpenID Connect integration
- Google authentication
- Advanced permission management
- Redis-based distributed rate limiting
- Audit logging and monitoring
- Comprehensive automated security testing
- Docker and Docker Compose
- CI/CD pipeline
- Cloud deployment
- Production monitoring and logging

---

## Author

**Abhishek Kumar**

B.Tech Computer Science & Engineering

GitHub: [https://github.com/Abhi-18-ai](https://github.com/)

---

**Project Status:** Under Development

**Goal:** Build a secure, scalable, and production-oriented authentication and authorization backend using FastAPI.
