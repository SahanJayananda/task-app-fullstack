# from fastapi import FastAPI
# from pydantic import BaseModel
# app = FastAPI()

# tasks = []

# @app.get("/")
# def read_root():
#     return {"Hello": "World"}

# # Add a second endpoint to main.py: when someone visits /hello, return a JSON message like {"message": "Hello from my first API!"}. Save the file (the server auto-reloads), then open http://127.0.0.1:8000/hello in your browser.
# @app.get("/hello")
# def read_hello():
#     return {"message": "Hello from my first API!"}

# # Add a new endpoint /greet/{name} that captures a name from the URL and returns a JSON greeting using it — e.g. {"message": "Hello, Sahan!"}.
# @app.get("/greet/{name}")
# def greet(name):
#     return {"message": f"Hello, {name}!"}

# # Add a /search endpoint that takes a query parameter keyword and returns it in a JSON message like {"you_searched_for": "python"}. Then visit it in your browser as /search?keyword=python — and try a couple of different keywords after the ?.
# @app.get("/search")
# def search(keyword, limit="10"):
#     return {"keyword": keyword, "limit": limit}

# Add from pydantic import BaseModel at the top of main.py.
# Define the Task model with text: str and done: bool = False.
# Add a POST endpoint /tasks that takes task: Task and returns it, like {"received": task}.
# Test it in /docs: open POST /tasks → "Try it out" → send {"text": "buy milk"} → Execute. Then try sending a broken body (leave out text) and watch FastAPI reject it automatically.



# class Task(BaseModel):
#     text: str
#     done: bool = False

# class Person(BaseModel):
#     name: str
#     age: int

# Add a tasks = [] list near the top (just after app = FastAPI()).
# Change your POST /tasks so it appends the task to that list and returns a confirmation.
# Add a GET /tasks that returns the whole list.
# Test in /docs: POST two or three tasks, then GET /tasks and watch them all come back.
# @app.post("/tasks")
# def create_task(task: Task):
#     tasks.append(task)
#     return {"received": task}

# @app.get("/tasks")
# def get_tasks():
#     return {"tasks": tasks}

# # @app.post("/persons")
# # def create_person(person: Person):
# #     return {"received": person}

# @app.get("/tasks/{task_id}")
# def get_task(task_id: int):
#     return {"task": tasks[task_id - 1]}

# @app.delete("/tasks/{task_id}")
# def delete_task(task_id: int):
#     deleted_task = tasks.pop(task_id - 1)
#     return {"deleted": deleted_task}

# @app.put("/tasks/{task_id}")
# def update_task(task_id: int, updated_task: Task):
#     tasks[task_id - 1] = updated_task
#     return {"message": "Task updated", "task": updated_task}

from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker
from fastapi.middleware.cors import CORSMiddleware

DATABASE_PATH = Path(__file__).with_name("app.db")
engine = create_engine(f"sqlite:///{DATABASE_PATH}")
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

class TaskDB(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True)
    text = Column(String)
    done = Column(Boolean, default=False)

Base.metadata.create_all(engine)

class Task(BaseModel):
    text: str
    done: bool = False

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # allow any origin (fine for learning)
    allow_methods=["*"],      # allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],
)

@app.post("/tasks")
def create_task(task: Task):
    db = SessionLocal()
    new_task = TaskDB(text=task.text, done=task.done)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    db.close()
    return {"message": "Task added successfully", "task": {"id": new_task.id, "text": new_task.text, "done": new_task.done}}

@app.get("/tasks")
def get_tasks():
    db = SessionLocal()
    tasks = db.query(TaskDB).all()
    if not tasks:
        db.close()
        raise HTTPException(status_code=404, detail="No tasks found")
    db.close()
    return {"tasks": [{"id": task.id, "text": task.text, "done": task.done} for task in tasks]}

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    db = SessionLocal()
    task = db.query(TaskDB).filter(TaskDB.id == task_id).first()
    db.close()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"task": {"id": task.id, "text": task.text, "done": task.done}}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    db = SessionLocal()
    task = db.query(TaskDB).filter(TaskDB.id == task_id).first()
    if task is None:
        db.close()
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    db.close()
    return {"message": "Task deleted successfully"}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    db = SessionLocal()
    task = db.query(TaskDB).filter(TaskDB.id == task_id).first()
    if task is None:
        db.close()
        raise HTTPException(status_code=404, detail="Task not found")
    task.text = updated_task.text
    task.done = updated_task.done
    db.commit()
    db.close()
    return {"message": "Task updated successfully", "task": {"id": task.id, "text": task.text, "done": task.done}}