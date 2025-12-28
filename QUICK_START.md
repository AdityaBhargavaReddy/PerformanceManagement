# Quick Start Guide

## Step 1: Set up PostgreSQL Database

You have PostgreSQL running, but you need to configure it. Choose one:

### Option A: Create database with default credentials
Run as PostgreSQL superuser:
```sql
CREATE DATABASE performance_db;
CREATE USER "user" WITH PASSWORD 'password';
GRANT ALL PRIVILEGES ON DATABASE performance_db TO "user";
\c performance_db
GRANT ALL ON SCHEMA public TO "user";
```

### Option B: Use your existing PostgreSQL credentials
Create a `.env` file with your credentials:
```env
DATABASE_URL=postgresql://your_user:your_password@localhost:5432/your_database
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=True
```

## Step 2: Create the .env file (if using default credentials)

Copy the example file:
```bash
copy env.example .env
```

Or create `.env` with:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/performance_db
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=True
```

## Step 3: Create database tables

```bash
python init_db.py
```

## Step 4: Run the server

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Step 5: Test the API

1. Open http://127.0.0.1:8000/docs
2. Register a new user at `/api/v1/auth/register`
3. Login at `/api/v1/auth/login`


