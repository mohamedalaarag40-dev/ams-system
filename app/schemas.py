from pydantic import BaseModel
from typing import Optional


class MachineCreate(BaseModel):
    name: str
    code: str
    category: str
    status: Optional[str] = "RUNNING"


class EngineerCreate(BaseModel):
    name: str
    department: str
    assigned_area: str


class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = ""
    start_date: Optional[str] = ""
    target_date: Optional[str] = ""
    status: Optional[str] = "OPEN"


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    priority: Optional[str] = "MEDIUM"
    status: Optional[str] = "TODO"
    machine_id: Optional[int] = None
    engineer_id: Optional[int] = None
    project_id: Optional[int] = None
    due_date: Optional[str] = ""
