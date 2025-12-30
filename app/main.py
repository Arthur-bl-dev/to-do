from nanoid import generate
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
from enum import Enum
from fastapi import HTTPException
from tinydb import TinyDB, Query
import json
from app.redis_client import redis_client
from app.clustering import extract_category_name
# from apscheduler.schedulers.background import BackgroundScheduler

app = FastAPI()

db = TinyDB("db.json")
tasks = db.table("tasks")

class TaskStatus(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"
    cancelled = "cancelled"

class TaskCreate(BaseModel):
    title: str
    description: str

class Task(TaskCreate):
    id: str
    status: TaskStatus
    category: str
    createdAt: str
    updatedAt: str

# scheduler = BackgroundScheduler()

# TESTE - Cancelar tasks pendentes a cada 1 minuto 
# def cancel_pending_tasks():
#     TaskQuery = Query()
#     filtered_tasks = tasks.search(TaskQuery.status == TaskStatus.pending.value)
#     now = datetime.now().isoformat()

#     print(f"Found {len(filtered_tasks)} pending tasks")
#     for task in filtered_tasks:
#         task["status"] = TaskStatus.cancelled.value
#         task["updatedAt"] = now
#         tasks.update(task, TaskQuery.id == task['id'])
#         redis_client.delete(f"tasks:{task['id']}")

#     print(f"Cancelled {len(filtered_tasks)} pending tasks")

# scheduler.add_job(
#     cancel_pending_tasks,
#     trigger="interval",
#     minutes=1  # ⏱ roda a cada 1 minuto
# )

# scheduler.start()

@app.post("/tasks")
def add_task(task: TaskCreate):
    now = datetime.now().isoformat()
    category = extract_category_name(task.title + " " + task.description)
    task_data = { "status": "pending", **task.model_dump(), "id": generate(size=10), "category": category, "createdAt": now, "updatedAt": now}
    tasks.insert(task_data)
    
    redis_client.delete("tasks:all")

    return {"success": True, "id": task_data["id"]}

@app.delete("/tasks/{taskId}")
def remove_task(taskId: str):
    redis_client.delete("tasks:all")
    redis_client.delete(f"tasks:{taskId}")
    Task = Query()

    # Busca a task pelo id
    task = tasks.get(Task.id == taskId)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Remove a task da database
    tasks.remove(Task.id == taskId)

    return {"success": True}

@app.get("/tasks/{taskId}")
def get_task(taskId: str):
    cached = redis_client.get(f"tasks:{taskId}")

    if cached:
        return json.loads(cached)
    
    Task = Query()

    # Busca a task pelo id
    task = tasks.get(Task.id == taskId)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    response = {
        "success": True,
        "data": task
    }

    redis_client.setex(f"tasks:{taskId}", 60, json.dumps(response))

    # Retorna a task com o id
    return response

@app.put("/tasks/{taskId}")
def update_task(taskId: str, updatedTask: TaskCreate):
    Task = Query()

    # Busca a task pelo id
    task = tasks.get(Task.id == taskId)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    now = datetime.now().isoformat()
    task_data = {**task, **updatedTask.model_dump(), "status": task["status"], "updatedAt": now}

    # Atualiza a task na database
    tasks.update(task_data, Task.id == taskId)

    response = {
        "success": True,
        "id": task_data["id"]
    }

    redis_client.setex(f"tasks:{taskId}", 60, json.dumps(response))
    redis_client.delete("tasks:all")

    # Retorna o id da task atualizada
    return response

@app.get("/tasks")
def get_all_tasks():
    cached = redis_client.get("tasks:all")

    if cached:
        return json.loads(cached)
  
    data = tasks.all()

    response = {
        "success": True,
        "data": data
    }

    redis_client.setex("tasks:all", 60, json.dumps(response))

    return response

@app.put("/tasks/{taskId}/status")
def change_task_status(taskId: str, status: TaskStatus):
    cached = redis_client.get(f"tasks:{taskId}")

    if cached:
        return json.loads(cached)
    
    Task = Query()

    # Busca a task pelo id
    task = tasks.get(Task.id == taskId)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    now = datetime.now().isoformat()

    task_data = {**task, "status": status, "updatedAt": now}

    tasks.update(task_data, Task.id == taskId)

    response = {
        "success": True,
        "id": task_data["id"]
    }

    redis_client.setex(f"tasks:{taskId}", 60, json.dumps(response))

    return response

@app.get("/")
def root():

    return {"success": True, "message": "Hello World"}