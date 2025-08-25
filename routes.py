from fastapi import APIRouter, HTTPException
from typing import List
from models import Task

# Create router
router = APIRouter()

# Fake DB
tasks: List[Task] = []

# Get all tasks
@router.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks

# Get single task by ID
@router.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# Create new task
@router.post("/tasks", response_model=Task)
def create_task(task: Task):
    tasks.append(task)
    return task

# Update task
@router.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: Task):
    for i, t in enumerate(tasks):
        if t.id == task_id:
            tasks[i] = updated_task
            return updated_task
    raise HTTPException(status_code=404, detail="Task not found")

# Delete task
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, t in enumerate(tasks):
        if t.id == task_id:
            del tasks[i]
            return {"message": "Task deleted successfully"}
    raise HTTPException(status_code=404, detail="Task not found")
