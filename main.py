from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import psycopg
import os

class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None


app = FastAPI()


connection = psycopg.connect(os.getenv("DATABASE_URL"))
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id SERIAL PRIMARY KEY,
        title TEXT NOT NULL,
        done BOOLEAN NOT NULL DEFAULT FALSE
    );
""")
connection.commit()


TASKS = [
    {"title": "studying quantum mechanics", "done": False},
    {"title": "playing football", "done": False},
    {"title": "watching my favourite movie", "done": False}
]


def fix_task_format(row):
    return {
        "id": row[0],
        "title": row[1],
        "done": bool(row[2])
    }


def fix_output_format(rows):
    return [fix_task_format(row) for row in rows]


cursor.execute("SELECT COUNT(*) FROM tasks;")
count = cursor.fetchone()[0]

if count == 0:
    for task in TASKS:
        cursor.execute(
            """
            INSERT INTO tasks(title, done)
            VALUES (%s, %s)
            """,
            (task["title"], task["done"])
        )
    connection.commit()


@app.get("/")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/tasks", description="Retrieve all tasks")
def get_tasks(done: Optional[bool] = None):
    if done is not None:
        cursor.execute(
            "SELECT * FROM tasks WHERE done = %s;",
            (done,)
        )
    else:
        cursor.execute("SELECT * FROM tasks;")

    rows = cursor.fetchall()
    return fix_output_format(rows)


@app.get("/tasks/{id}")
def get_task(id: int):
    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s",
        (id,)
    )

    row = cursor.fetchone()

    if row:
        return fix_task_format(row)

    return JSONResponse(
        status_code=404,
        content={
            "error": f"Task {id} not found"
        }
    )


@app.post("/tasks", description="Create a new task")
def post_task(task: TaskCreate):
    if not task.title.strip():
        return JSONResponse(
            status_code=400,
            content={"error": "Title cannot be empty"}
        )

    cursor.execute(
        """
        INSERT INTO tasks(title, done)
        VALUES (%s, FALSE)
        RETURNING id
        """,
        (task.title,)
    )

    new_id = cursor.fetchone()[0]
    connection.commit()

    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s",
        (new_id,)
    )

    new_task = fix_task_format(cursor.fetchone())

    return JSONResponse(
        status_code=201,
        content=new_task
    )


@app.put("/tasks/{id}", description="Update task title or completion status")
def update_task(id: int, task: TaskUpdate):
    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s",
        (id,)
    )

    if cursor.fetchone():
        if task.title is not None and not task.title.strip():
            return JSONResponse(
                status_code=400,
                content={"error": "Empty/invalid body"}
            )

        elif task.title is not None and task.done is not None:
            cursor.execute(
                """
                UPDATE tasks
                SET title = %s, done = %s
                WHERE id = %s
                """,
                (task.title, task.done, id)
            )

        elif task.done is not None:
            cursor.execute(
                """
                UPDATE tasks
                SET done = %s
                WHERE id = %s
                """,
                (task.done, id)
            )

        elif task.title is not None:
            cursor.execute(
                """
                UPDATE tasks
                SET title = %s
                WHERE id = %s
                """,
                (task.title, id)
            )

        else:
            return JSONResponse(
                status_code=400,
                content={"error": "Empty/invalid body"}
            )

        connection.commit()

        cursor.execute(
            "SELECT * FROM tasks WHERE id = %s",
            (id,)
        )

        updated_task = fix_task_format(cursor.fetchone())

        return updated_task

    return JSONResponse(
        status_code=404,
        content={"error": "Unknown id"}
    )


@app.delete(
    "/tasks/{id}",
    status_code=204,
    description="Delete a task by id"
)
def delete_task(id: int):
    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s",
        (id,)
    )

    if cursor.fetchone():
        cursor.execute(
            "DELETE FROM tasks WHERE id = %s",
            (id,)
        )

        connection.commit()
        return

    return JSONResponse(
        status_code=404,
        content={"error": "Unknown id"}
    )

