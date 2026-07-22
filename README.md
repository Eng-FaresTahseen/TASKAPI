# Task API — A3

## Overview

This project extends the Task API from A2 by replacing the local SQLite database with PostgreSQL running in Docker.

The application and database are containerized and managed using Docker Compose, allowing the entire stack to be started with a single command.

## Architecture

The application consists of two main services:

- **API**: A FastAPI application running inside a Docker container.
- **Database**: A PostgreSQL 16 database running inside a separate Docker container.

PostgreSQL data is stored in a Docker volume to ensure persistence across container restarts.

```text
Client
  │
  ▼
FastAPI Container
  │
  │ PostgreSQL Connection
  ▼
PostgreSQL Container
  │
  ▼
Docker Volume
```

## Technologies

- Python 3.12
- FastAPI
- PostgreSQL 16
- Psycopg
- Docker
- Docker Compose

## Environment Variables

The PostgreSQL connection string is provided through the `DATABASE_URL` environment variable.

The `.env` file is gitignored and should not be committed to the repository.

A `.env.example` file is included to show the required environment variable configuration.

Example:

```env
DATABASE_URL=postgresql://taskuser:taskpassword@db:5432/taskdb
```

## Running the Application

Make sure Docker Desktop is running, then start the complete stack with:

```bash
docker compose up --build
```

The API will be available at:

```text
http://localhost:8000
```

Swagger API documentation is available at:

```text
http://localhost:8000/docs
```

To stop the application:

```bash
docker compose down
```

## Database

PostgreSQL runs as a separate Docker service using the official PostgreSQL 16 image.

The database uses a Docker volume:

```text
postgres_data
```

This volume stores PostgreSQL data independently from the database container.

## Persistence Verification

Persistence was verified by performing the following steps:

1. Started the application and PostgreSQL database using Docker Compose.
2. Created new tasks through the API.
3. Stopped the application and database containers using:

```bash
docker compose down
```

4. Started the complete stack again using:

```bash
docker compose up --build
```

5. Retrieved the tasks again through the API.

The previously created tasks were still present after restarting the application and containers.

This confirms that the PostgreSQL data persists through container restarts because it is stored in the Docker volume.

## Storage Migration

The application originally used SQLite for local storage in A2.

In A3, the storage layer was switched to PostgreSQL running in Docker.

The FastAPI application now connects to PostgreSQL using Psycopg, while the PostgreSQL data is persisted using a Docker volume.

The API endpoints remain functionally the same while the underlying database implementation has been changed from SQLite to PostgreSQL.

## Docker Compose

The complete stack can be started with a single command:

```bash
docker compose up --build
```

Docker Compose starts:

- The FastAPI application container.
- The PostgreSQL database container.
- The PostgreSQL persistent volume.

This provides a reproducible local environment where the application and database run together.

## Project Structure

```text
TaskAPI/
│
├── main.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint      | Description           |
| ------ | ------------- | --------------------- |
| GET    | `/`           | API information       |
| GET    | `/health`     | Health check          |
| GET    | `/tasks`      | Retrieve all tasks    |
| GET    | `/tasks/{id}` | Retrieve a task by ID |
| POST   | `/tasks`      | Create a new task     |
| PUT    | `/tasks/{id}` | Update a task         |
| DELETE | `/tasks/{id}` | Delete a task         |

## Conclusion

A3 demonstrates the transition from a local SQLite-based application to a containerized application using PostgreSQL.

The API and database run as separate Docker services, PostgreSQL data is persisted using a Docker volume, and the entire stack can be started with a single `docker compose up` command.

The persistence test confirmed that application data survives both application and container restarts.
