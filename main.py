from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
import sqlite3 as sq

class TaskCreate(BaseModel):
    title: str


app = FastAPI()


connection = sq.connect("tasks.db", check_same_thread=False)
cursor = connection.cursor()
cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS tasks(
               id INTEGER PRIMARY KEY,
               title TEXT ,
               done BOOLEAN
               );
""")
connection.commit()

cursor.execute("SELECT COUNT(*) FROM tasks;")
count = cursor.fetchone()[0]

TASKS = [{"id" : 1, "title" : "studying quantum mechanics", "done" : False}, {"id" : 2, "title" : "playing football", "done" : False}, {"id" : 3, "title" : "watching my favourite movie", "done" : False}]

def fix_task_format(row):
    task = {
        "id" : row[0],
        "title" : row[1],
        "done" : bool(row[2])
    }
    return task 

def fix_output_format(rows):
    return [fix_task_format(row) for row in rows]


if (count == 0):
    for t in TASKS :
        cursor.execute("""INSERT INTO tasks(title , done)
                    VALUES 
                       (? , ?)
                    """ , (t["title"] , t["done"]))
    connection.commit()


@app.get("/")
def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
def health():
    return { "status": "ok" }

@app.get("/tasks",description="Retrieve all tasks")
def get_tasks(done : Optional[bool] = None):
    if (done != None):
        cursor.execute("SELECT * FROM tasks WHERE done = ?;" , (done,))
    else:
        cursor.execute("SELECT * FROM tasks;")
    rows = cursor.fetchall()
    tasks = fix_output_format(rows)
    return tasks

@app.get("/tasks/{id}")
def get_task(id:int):
    cursor.execute("SELECT * FROM tasks WHERE id = ?" , (id , ))
    row = cursor.fetchone()
    if (row) :
        task = fix_task_format(row)
        return task
    return JSONResponse(
    status_code=404,
    content={
        "error": f"Task {id} not found"
    }
)

@app.post("/tasks",description="Create a new task")
def post_task(task: TaskCreate):
    if not task.title.strip(): return JSONResponse(status_code = 400 , content = {"error": "Title cannot be empty"})
    cursor.execute("""
                INSERT INTO tasks(title , done)
                VALUES (? , 0)
                    """ , (task.title ,))
    connection.commit()
    cursor.execute("SELECT * FROM tasks WHERE id = ?" , (cursor.lastrowid,))
    new_task = fix_task_format(cursor.fetchone())
    return JSONResponse(status_code = 201 , content = new_task)

class TaskUpdate(BaseModel):
    title : Optional[str] = None
    done : Optional[bool] = None


@app.put("/tasks/{id}",description="Update task title or completion status")
def update_task(id:int , task:TaskUpdate):
    cursor.execute("SELECT * FROM tasks WHERE id = ?" , (id ,))
    if (cursor.fetchone()):
        if task.title is not None and not task.title.strip():
            return JSONResponse(status_code = 400 , content = {"error" : "Empty/invalid body"})
        elif task.title is not None and task.done is not None :
            cursor.execute("""
                        UPDATE tasks
                        SET title = ? , done = ?
                        WHERE id = ?
                        """ , (task.title , task.done , id))
        elif task.done is not None:
            cursor.execute("""
                        UPDATE tasks
                        SET done = ?
                        WHERE id = ?
                        """ , (task.done , id))
        elif task.title is not None :
            cursor.execute("""
                        UPDATE tasks
                        SET title = ?
                        WHERE id = ?
                        """ , (task.title , id))
        else:
            return JSONResponse(
                    status_code=400,
                    content={"error": "Empty/invalid body"}
                )
        connection.commit()
        cursor.execute("SELECT * FROM tasks WHERE id = ?" , (id,))
        updated_task = fix_task_format(cursor.fetchone())
        return updated_task
    return JSONResponse(status_code = 404 , content = {"error" : "Unknown id"})


@app.delete("/tasks/{id}" , status_code = 204 , description="Delete a task by id")
def delete_task(id:int):
    cursor.execute("SELECT * FROM tasks WHERE id = ?" , (id ,))
    if (cursor.fetchone()):
        cursor.execute("DELETE FROM tasks WHERE id = ?" , (id ,))
        connection.commit()
        return
    return JSONResponse(status_code = 404 , content = {"error" : "Unknown id"})