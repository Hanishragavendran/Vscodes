from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 1. Our "Database" (just a Python list)
tasks_db = [
    {"id": 1, "title": "Buy groceries", "completed": False},
    {"id": 2, "title": "Learn FastAPI", "completed": True}
]

# 2. Our Data Model (defines what a Task looks like)
class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

# --- THE 6 ENDPOINTS ---

# 1. LIST all tasks
@app.get("/tasks")
def get_all_tasks():
    return tasks_db

# 2. GET a single task by ID
@app.get("/tasks/{task_id}")
def get_single_task(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    # If not found, send an error
    raise HTTPException(status_code=404, detail="Task not found")

# 3. CREATE a new task
@app.post("/tasks")
def create_task(new_task: Task):
    tasks_db.append(new_task.dict())
    return {"message": "Task added!", "data": new_task}

# 4. UPDATE (Replace) a task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_data: Task):
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db[index] = updated_data.dict()
            return {"message": "Task updated successfully"}
    raise HTTPException(status_code=404, detail="Task not found")

# 5. SEARCH tasks by title (Query Parameter)
# Example URL: /tasks/search?name=Learn
@app.get("/tasks/search")
def search_tasks(name: str):
    results = [t for t in tasks_db if name.lower() in t["title"].lower()]
    return {"results": results}

# 6. DELETE a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(index)
            return {"message": f"Task {task_id} has been deleted"}
    raise HTTPException(status_code=404, detail="Task not found")