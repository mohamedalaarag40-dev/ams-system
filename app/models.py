from sqlalchemy import Column, Integer, String, Text, ForeignKey
from app.database import Base


class Machine(Base):
    __tablename__ = "machines"

    id       = Column(Integer, primary_key=True, index=True)
    name     = Column(String, nullable=False)
    code     = Column(String, nullable=False, unique=True)
    category = Column(String, nullable=False)   # ROBOT / CNC / LASER / CUTTING
    status   = Column(String, default="RUNNING")  # RUNNING / IDLE / MAINTENANCE / DOWN


class Engineer(Base):
    __tablename__ = "engineers"

    id            = Column(Integer, primary_key=True, index=True)
    name          = Column(String, nullable=False)
    department    = Column(String, nullable=False)
    assigned_area = Column(String, nullable=False)


class Project(Base):
    __tablename__ = "projects"

    id          = Column(Integer, primary_key=True, index=True)
    name        = Column(String, nullable=False)
    description = Column(Text)
    start_date  = Column(String)
    target_date = Column(String)
    status      = Column(String, default="OPEN")   # OPEN / IN_PROGRESS / DONE / ON_HOLD


class Task(Base):
    __tablename__ = "tasks"

    id           = Column(Integer, primary_key=True, index=True)
    title        = Column(String, nullable=False)
    description  = Column(Text)
    priority     = Column(String, default="MEDIUM")   # LOW / MEDIUM / HIGH / CRITICAL
    status       = Column(String, default="TODO")     # TODO / IN_PROGRESS / DONE
    machine_id   = Column(Integer, ForeignKey("machines.id"), nullable=True)
    engineer_id  = Column(Integer, ForeignKey("engineers.id"), nullable=True)
    project_id   = Column(Integer, ForeignKey("projects.id"), nullable=True)
    due_date     = Column(String)
