# Performance Management System API

A FastAPI-based Performance Management System with authentication, goals, KRAs (Key Result Areas), appraisals, appraisal cycles, and feedback system.

## Features

- **User Authentication**: JWT-based authentication with role-based access control
- **Goals Management**: Create, update, and track performance goals
- **KRA Management**: Manage Key Result Areas with scoring
- **Appraisal Cycles**: Manage appraisal periods with deadlines
- **Appraisals**: Multi-stage review process (Self → Manager → HR → Completed)
- **Feedback System**: Peer, upward, downward, and 360-degree feedback

## Tech Stack

- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Database
- **JWT**: Authentication tokens
- **Pydantic**: Data validation
- **Alembic**: Database migrations (recommended)

## Project Structure

```
performance_service/
├── app/
│   ├── main.py                     # Application entry point
│   ├── core/                       # Core configurations & security
│   ├── api/v1/                     # API routes
│   ├── models/                     # SQLAlchemy models
│   ├── schemas/                    # Pydantic schemas
│   ├── services/                   # Business logic
│   ├── repository/                 # Database access layer
│   ├── db/                         # Database setup
│   └── utils/                      # Helper utilities
├── tests/                          # Unit & integration tests
├── alembic/                        # DB migrations
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd performance_service
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp env.example .env
# Edit .env with your configuration
```

5. **Set up the database**
```bash
# Create PostgreSQL database (PostgreSQL must be installed and running)
createdb performance_db

# OR using psql:
psql -U postgres
CREATE DATABASE performance_db;

# The application will automatically create tables on startup
# Alternatively, you can manually initialize tables:
python -m app.db.init_db
```

6. **Run the application**
```bash
# From the performance_service directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# OR if running from parent directory:
cd performance_service
uvicorn app.main:app --reload
```

**Note:** The application will automatically create all database tables on startup if they don't exist. Make sure PostgreSQL is running and the `DATABASE_URL` in `.env` is correct.

## Docker Setup

1. **Build and run with Docker Compose**
```bash
docker-compose up -d
```

This will start:
- PostgreSQL database
- FastAPI application

## API Documentation

Once the server is running, access the interactive API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Authentication

The API uses JWT tokens for authentication. To authenticate:

1. Register a user: `POST /api/v1/auth/register`
2. Login: `POST /api/v1/auth/login`
3. Use the access token in subsequent requests: `Authorization: Bearer <token>`

## User Roles

- **admin**: Full system access
- **hr**: HR operations and appraisals
- **manager**: Can review direct reports
- **employee**: Can manage own goals and KRAs

## API Endpoints

### Authentication
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/register` - Register a new user
- `GET /api/v1/auth/me` - Get current user information

### Goals
- `GET /api/v1/goals` - List goals
- `POST /api/v1/goals` - Create goal
- `GET /api/v1/goals/{id}` - Get goal
- `PUT /api/v1/goals/{id}` - Update goal
- `DELETE /api/v1/goals/{id}` - Delete goal

### KRAs
- `GET /api/v1/kras` - List KRAs
- `POST /api/v1/kras` - Create KRA
- `GET /api/v1/kras/{id}` - Get KRA
- `PUT /api/v1/kras/{id}` - Update KRA
- `DELETE /api/v1/kras/{id}` - Delete KRA

### Appraisal Cycles
- `GET /api/v1/appraisal-cycles` - List cycles
- `POST /api/v1/appraisal-cycles` - Create cycle
- `GET /api/v1/appraisal-cycles/{id}` - Get cycle
- `PUT /api/v1/appraisal-cycles/{id}` - Update cycle
- `DELETE /api/v1/appraisal-cycles/{id}` - Delete cycle

### Appraisals
- `GET /api/v1/appraisals` - List appraisals
- `POST /api/v1/appraisals` - Create appraisal
- `GET /api/v1/appraisals/{id}` - Get appraisal
- `PUT /api/v1/appraisals/{id}` - Update appraisal
- `DELETE /api/v1/appraisals/{id}` - Delete appraisal

### Feedbacks
- `GET /api/v1/feedbacks` - List feedbacks
- `POST /api/v1/feedbacks` - Create feedback
- `GET /api/v1/feedbacks/{id}` - Get feedback
- `PUT /api/v1/feedbacks/{id}` - Update feedback
- `DELETE /api/v1/feedbacks/{id}` - Delete feedback
- `POST /api/v1/feedbacks/{id}/submit` - Submit feedback (draft → submitted)

## Example API Requests

### Register a User
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword",
    "full_name": "John Doe",
    "role": "employee"
  }'
```

### Login
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "securepassword"
  }'
```

### Create a Goal (with authentication token)
```bash
curl -X POST "http://localhost:8000/api/v1/goals" \
  -H "Authorization: Bearer <your_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Increase sales by 20%",
    "description": "Q4 sales target",
    "user_id": 1,
    "status": "active",
    "target_value": 20.0,
    "unit": "percentage"
  }'
```

## Troubleshooting

### 500 Error on Registration
If you're getting a 500 error when trying to register:

1. **Check Database Connection**: Make sure PostgreSQL is running
   ```bash
   # On Windows (if installed as service)
   # Check if PostgreSQL service is running in Services
   
   # On Linux/Mac
   sudo systemctl status postgresql
   # OR
   pg_isready
   ```

2. **Verify Database URL**: Check your `.env` file has the correct `DATABASE_URL`
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/performance_db
   ```
   Replace `username` and `password` with your PostgreSQL credentials.

3. **Create Database**: Make sure the database exists
   ```bash
   psql -U postgres
   CREATE DATABASE performance_db;
   \q
   ```

4. **Check Tables**: The application creates tables automatically on startup. Check the console output for any errors. You should see "Database tables created successfully!" on startup.

5. **Test Connection**: Try connecting manually
   ```bash
   psql -U username -d performance_db -h localhost
   ```

6. **Check Logs**: Look at the application console output for detailed error messages

### Common Issues

- **Import Errors**: Make sure you're running from the correct directory and have installed all dependencies with `pip install -r requirements.txt`
- **Database Connection Errors**: Verify PostgreSQL is running and credentials in `.env` are correct
- **Port Already in Use**: Change the port in the uvicorn command: `--port 8001`
- **Module Not Found**: Ensure you're in the `performance_service` directory or set PYTHONPATH
- **Tables Not Created**: Check database permissions and ensure the user has CREATE TABLE privileges

## Development

### Running Tests
```bash
pytest tests/
```

### Database Migrations
```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

### Manual Database Initialization
If you want to manually initialize the database:
```bash
python -m app.db.init_db
```

## Environment Variables

Create a `.env` file in the `performance_service` directory with the following variables:

```env
# Database
DATABASE_URL=postgresql://username:password@localhost:5432/performance_db

# JWT
SECRET_KEY=your-secret-key-change-in-production-use-openssl-rand-hex-32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application
APP_NAME=Performance Management API
DEBUG=True
API_V1_STR=/api/v1

# CORS
BACKEND_CORS_ORIGINS=["http://localhost:3000","http://localhost:8000"]
```

## License

MIT
