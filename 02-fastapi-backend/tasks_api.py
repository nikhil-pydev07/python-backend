from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from fastapi.responses import HTMLResponse

DATABASE_URL = "sqlite:///./tasks.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class TaskTable(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String)
    task_title = Column(String)
    budget = Column(Integer)
    is_paid = Column(Boolean)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ClientTask(BaseModel):
    client_name: str
    task_title: str
    budget: int
    is_paid: bool = False

app = FastAPI(title="Nikhil's Database Backend API")

@app.post("/tasks/add")
def create_order(task: ClientTask, db: Session = Depends(get_db)):
    if task.budget <= 0:
        raise HTTPException(status_code=404, detail="Budget must be greater than 0")
    tasks = TaskTable(
        client_name=task.client_name,
        task_title=task.task_title,
        budget=task.budget,
        is_paid=task.is_paid
    )
    db.add(tasks)
    db.commit()
    db.refresh(tasks)
    return {"message": "Saved permanently to SQLite DB!", "order": tasks}

@app.get("/tasks")
def list_orders(db: Session = Depends(get_db)):
    return db.query(TaskTable).all()

@app.put("/tasks/{task_id}/toggle-paid")
def toggle_paid(task_id: int, db: Session = Depends(get_db)):
    task = db.query(TaskTable).filter(TaskTable.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.is_paid = not task.is_paid
    db.commit()
    return {"message": "Payment status updated"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(TaskTable).filter(TaskTable.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    with open("tasks.html", "r", encoding="utf-8") as f:
        return f.read()