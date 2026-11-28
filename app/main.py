
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.storage import load_tasks, save_tasks


# Initialize the FastAPI application
app = FastAPI()


# Define the frontend directory
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


# Serve CSS and JavaScript files
app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)


# Task data model
class TaskCreate(BaseModel):
    title: str
    status: str


# Load saved tasks
tasks = load_tasks()


# Serve the frontend
@app.get("/")
def show_frontend():
    return FileResponse(FRONTEND_DIR / "index.html")


# Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# Create a new task
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    new_id = max(
        (item["id"] for item in tasks),
        default=0
    ) + 1

    new_task = {
        "id": new_id,
        **task.model_dump()
    }

    tasks.append(new_task)
    save_tasks(tasks)

    return new_task


# Update an existing task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskCreate):
    for existing_task in tasks:
        if existing_task["id"] == task_id:
            existing_task.update(task.model_dump())
            save_tasks(tasks)
            return existing_task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# Delete an existing task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, existing_task in enumerate(tasks):
        if existing_task["id"] == task_id:
            deleted_task = tasks.pop(index)
            save_tasks(tasks)

            return {
                "message": "Task deleted successfully",
                "task": deleted_task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )

