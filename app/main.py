import os
from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from uuid import uuid4
from app.workflow import run_workflow

from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel
from uuid import uuid4

from app.workflow import run_workflow

app = FastAPI(title="Akaion LifeOS Workflow Service")

# Kjo është “database” shumë e thjeshtë në RAM (për demo)
TASKS = {}

class CreateTaskRequest(BaseModel):
    type: str
    user_id: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/tasks")
def create_task(payload: CreateTaskRequest, background_tasks: BackgroundTasks):
    task_id = str(uuid4())

    TASKS[task_id] = {
        "id": task_id,
        "type": payload.type,
        "user_id": payload.user_id,
        "status": "QUEUED",
        "logs": [],
        "result": None,
    }

    # Nis workflow-n në background (pa pritur)
    background_tasks.add_task(run_workflow, TASKS[task_id])

    return {"task_id": task_id, "status": "QUEUED"}

@app.get("/tasks/{task_id}")
def get_task(task_id: str):
    task = TASKS.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
