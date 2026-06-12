from fastapi import APIRouter, Depends, Form
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Machine

router = APIRouter(prefix="/machines", tags=["machines"])


@router.get("")
def get_machines(db: Session = Depends(get_db)):
    return db.query(Machine).all()


@router.post("")
def add_machine(
    name: str = Form(...),
    code: str = Form(...),
    category: str = Form(...),
    db: Session = Depends(get_db)
):
    new_machine = Machine(
        name=name,
        code=code,
        category=category,
        status="RUNNING"
    )

    db.add(new_machine)
    db.commit()

    return RedirectResponse(
        "/machines-dashboard",
        status_code=303
    )


@router.post("/{machine_id}/status")
def update_status(
    machine_id: int,
    status: str = Form(...),
    db: Session = Depends(get_db)
):
    machine = db.query(Machine).filter(
        Machine.id == machine_id
    ).first()

    if machine:
        machine.status = status
        db.commit()

    return RedirectResponse(
        "/machines-dashboard",
        status_code=303
    )


@router.post("/{machine_id}/delete")
def delete_machine(
    machine_id: int,
    db: Session = Depends(get_db)
):
    machine = db.query(Machine).filter(
        Machine.id == machine_id
    ).first()

    if machine:
        db.delete(machine)
        db.commit()

    return RedirectResponse(
        "/machines-dashboard",
        status_code=303
    )