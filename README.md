# Task API

A simple CRUD API built with FastAPI.

This API allows creating, reading, updating, and deleting tasks.

## Run the API

Install FastAPI and Uvicorn:

```bash
pip install fastapi uvicorn
```

Run the server:

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint    | Description       |
| ------ | ----------- | ----------------- |
| GET    | /tasks      | Get all tasks     |
| GET    | /tasks/{id} | Get task by id    |
| POST   | /tasks      | Create a new task |
| PUT    | /tasks/{id} | Update a task     |
| DELETE | /tasks/{id} | Delete a task     |

## Example

Request:

```bash
curl -i http://localhost:8000/tasks
```

Response:

```http
HTTP/1.1 200 OK

[
  {
    "id": 1,
    "title": "studying quantum mechanics",
    "done": false
  }
]
```

## Swagger UI

Screenshot of Swagger documentation:

![alt text](image.png)
