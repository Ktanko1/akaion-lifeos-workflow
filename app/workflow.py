import asyncio
from datetime import datetime

async def run_workflow(task: dict):
    task["status"] = "RUNNING"
    task["logs"].append(f"{now()} Started workflow")

    await step(task, "Step 1: Validate request", 1)
    await step(task, "Step 2: Do main work (mocked)", 2)
    await step(task, "Step 3: Generate result", 1)

    task["result"] = {"message": "Workflow finished successfully!"}
    task["status"] = "DONE"
    task["logs"].append(f"{now()} Done")

async def step(task: dict, msg: str, seconds: int):
    task["logs"].append(f"{now()} {msg}")
    await asyncio.sleep(seconds)

def now():
    return datetime.utcnow().isoformat() + "Z"
