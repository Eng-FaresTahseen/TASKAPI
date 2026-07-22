# Task API

A CRUD Task API built with FastAPI and SQLite.

## Features

- Create tasks
- Retrieve all tasks
- Retrieve a task by ID
- Filter tasks by completion status
- Update tasks
- Delete tasks
- Persistent data storage using SQLite

## Why SQLite?

SQLite was chosen because it is lightweight, simple to set up, and does not require a separate database server. The database is stored in a single file, and data persists across application restarts.

## Database

The application uses SQLite as its database.

The database file is:

`tasks.db`

The database contains a `tasks` table with the following columns:

- `id`: Integer primary key
- `title`: Task title
- `done`: Task completion status

## How to Run

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project

```bash
cd TaskAPI
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install fastapi uvicorn
```

### 6. Run the application

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## Database Screenshot

![Database Screenshot](docs/database.png)

## Example SQL Query

The following query returns all completed tasks:

```sql
SELECT * FROM tasks
WHERE done = 1;
```
