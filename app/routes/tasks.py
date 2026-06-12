from fastapi import APIRouter, Depends, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Task
from typing import Optional

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("")
def get_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()


@router.post("")
def add_task(
    title: str = Form(...),
    description: str = Form(""),
    priority: str = Form("MEDIUM"),
    machine_id: Optional[int] = Form(None),
    engineer_id: Optional[int] = Form(None),
    project_id: Optional[int] = Form(None),
    due_date: str = Form(""),
    db: Session = Depends(get_db)
):
    new = Task(
        title=title,
        description=description,
        priority=priority,
        status="TODO",
        machine_id=machine_id if machine_id else None,
        engineer_id=engineer_id if engineer_id else None,
        project_id=project_id if project_id else None,
        due_date=due_date
    )
    db.add(new)
    db.commit()
    return RedirectResponse("/tasks-dashboard", status_code=303)


@router.post("/{task_id}/status")
def update_status(task_id: int, status: str = Form(...), db: Session = Depends(get_db)):
    t = db.query(Task).filter(Task.id == task_id).first()
    if t:
        t.status = status
        db.commit()
    return RedirectResponse("/tasks-dashboard", status_code=303)


@router.post("/{task_id}/delete")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    t = db.query(Task).filter(Task.id == task_id).first()
    if t:
        db.delete(t)
        db.commit()
    return RedirectResponse("/tasks-dashboard", status_code=303)