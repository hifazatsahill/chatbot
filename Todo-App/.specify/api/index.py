from fastapi import FastAPI
from src.todo.manager import TodoManager

app = FastAPI()
todo = TodoManager()

@app.get("/")
def home():
    return {"status": "Todo API running"}

@app.post("/add")
def add_task(task: str):
    todo.add(task)
    return {"message": "Task added", "task": task}

@app.get("/list")
def list_tasks():
    return {"tasks": todo.list()}
