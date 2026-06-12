from fastapi import APIRouter, Depends, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Project
from typing import Optional

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("")
def get_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()


@router.post("")
def add_project(
    name: str = Form(...),
    description: str = Form(""),
    start_date: str = Form(""),
    target_date: str = Form(""),
    status: str = Form("OPEN"),
    db: Session = Depends(get_db)
):
    new = Project(
        name=name,
        description=description,
        start_date=start_date,
        target_date=target_date,
        status=status
    )
    db.add(new)
    db.commit()
    return RedirectResponse("/projects-dashboard", status_code=303)


@router.post("/{project_id}/status")
def update_status(project_id: int, status: str = Form(...), db: Session = Depends(get_db)):
    p = db.query(Project).filter(Project.id == project_id).first()
    if p:
        p.status = status
        db.commit()
    return RedirectResponse("/projects-dashboard", status_code=303)


@router.post("/{project_id}/delete")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    p = db.query(Project).filter(Project.id == project_id).first()
    if p:
        db.delete(p)
        db.commit()
    return RedirectResponse("/projects-dashboard", status_code=303)