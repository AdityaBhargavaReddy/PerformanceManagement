# Database Setup Instructions

## Option 1: Using Docker Compose (Recommended)

The easiest way to set up PostgreSQL is using Docker Compose:

```bash
docker-compose up -d db
```

This will start a PostgreSQL container with:
- User: `user`
- Password: `password`
- Database: `performance_db`
- Port: `5432`

Then create the tables:
```bash
python init_db.py
```

## Option 2: Local PostgreSQL Setup

1. **Install PostgreSQL** (if not already installed)
   - Windows: Download from https://www.postgresql.org/download/windows/
   - macOS: `brew install postgresql`
   - Linux: `sudo apt-get install postgresql`

2. **Create Database and User**
   ```sql
   CREATE DATABASE performance_db;
   CREATE USER user WITH PASSWORD 'password';
   GRANT ALL PRIVILEGES ON DATABASE performance_db TO user;
   ```

3. **Configure .env file**
   Create a `.env` file in the `performance_service` directory:
   ```env
   DATABASE_URL=postgresql://user:password@localhost:5432/performance_db
   SECRET_KEY=your-secret-key-change-in-production
   ```

4. **Create Tables**
   ```bash
   python init_db.py
   ```

## Option 3: Custom PostgreSQL Connection

Update the `.env` file with your PostgreSQL credentials:
```env
DATABASE_URL=postgresql://your_user:your_password@localhost:5432/your_database
```

Then run:
```bash
python init_db.py
```


