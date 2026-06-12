from fastapi import APIRouter, Depends, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Engineer

router = APIRouter(prefix="/engineers", tags=["engineers"])


@router.get("")
def get_engineers(
    db: Session = Depends(get_db)
):
    return db.query(Engineer).all()


@router.post("")
def add_engineer(
    name: str = Form(...),
    department: str = Form(...),
    assigned_area: str = Form(...),
    db: Session = Depends(get_db)
):
    engineer = Engineer(
        name=name,
        department=department,
        assigned_area=assigned_area
    )

    db.add(engineer)
    db.commit()

    return RedirectResponse(
        "/engineers-dashboard",
        status_code=303
    )


@router.post("/{engineer_id}/delete")
def delete_engineer(
    engineer_id: int,
    db: Session = Depends(get_db)
):
    engineer = db.query(Engineer).filter(
        Engineer.id == engineer_id
    ).first()

    if engineer:
        db.delete(engineer)
        db.commit()

    return RedirectResponse(
        "/engineers-dashboard",
        status_code=303
    )