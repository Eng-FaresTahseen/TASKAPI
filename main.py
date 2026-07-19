from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional

class TaskCreate(BaseModel):
    title: str


app = FastAPI()
tasks = [{"id" : 1, "title" : "studying quantum mechanics", "done" : False}, {"id" : 2, "title" : "playing football", "done" : False}, {"id" : 3, "title" : "watching my favourite movie", "done" : False}]

@app.get("/")
def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
def health():
    return { "status": "ok" }

@app.get("/tasks",description="Retrieve all tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{id}")
def get_task(id:int):
    for item in tasks :
        if (item["id"] == id):
            return item
    return JSONResponse(
    status_code=404,
    content={
        "error": f"Task {id} not found"
    }
)

@app.post("/tasks",description="Create a new task")
def post_task(task: TaskCreate):
    if tasks:
        new_id = tasks[-1]["id"] + 1
    else:
        new_id = 1
    if not task.title.strip(): return JSONResponse(status_code = 400 , content = {"error": "Title cannot be empty"})
    new_task = {"id":new_id , "title" : task.title , "done":False}
    tasks.append(new_task)
    return JSONResponse(status_code = 201 , content = new_task)

class TaskUpdate(BaseModel):
    title : Optional[str] = None
    done : Optional[bool] = None


@app.put("/tasks/{id}",description="Update task title or completion status")
def update_task(id:int , task:TaskUpdate):
    for item in tasks :
        if item["id"] == id :
            if task.title is not None:
                if not task.title.strip():
                    return JSONResponse(status_code = 400 , content = {"error" : "Empty/invalid body"})
                item["title"] = task.title
            if task.done is not None:
                item["done"] = task.done
            return item
    return JSONResponse(status_code = 404 , content = {"error" : "Unknown id"})


@app.delete("/tasks/{id}" , status_code = 204 , description="Delete a task by id")
def delete_task(id:int):
    for  index , item in enumerate(tasks) :
        if item["id"] == id :
            tasks.pop(index)
            return
    return JSONResponse(status_code = 404 , content = {"error" : "Unknown id"})