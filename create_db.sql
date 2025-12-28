-- SQL script to create the database and user for Performance Management System
-- Run this script as a PostgreSQL superuser (e.g., postgres user)

-- Create database
CREATE DATABASE performance_db;

-- Create user (if it doesn't exist)
DO $$
BEGIN
   IF NOT EXISTS (SELECT FROM pg_catalog.pg_user WHERE usename = 'user') THEN
      CREATE USER "user" WITH PASSWORD 'password';
   END IF;
END
$$;

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE performance_db TO "user";

-- Connect to the database and grant schema privileges
\c performance_db
GRANT ALL ON SCHEMA public TO "user";
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO "user";
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO "user";


