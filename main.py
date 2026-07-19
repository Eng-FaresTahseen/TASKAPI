from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()
tasks = [{"id" : 1, "title" : "studying quantum mechanics", "done" : False}, {"id" : 2, "title" : "playing football", "done" : False}, {"id" : 3, "title" : "watching my favourite movie", "done" : False}]

@app.get("/")
def root():
    return { "name": "Task API", "version": "1.0", "endpoints": ["/tasks"] }

@app.get("/health")
def health():
    return { "status": "ok" }

@app.get("/tasks")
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