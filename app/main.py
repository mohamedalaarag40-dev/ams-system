from fastapi import FastAPI, Request, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import models
from app.models import Machine, Engineer, Project, Task
from app.routes import machines, engineers, projects, tasks
from app.seed import seed

# ── Create tables & seed ──────────────────────────────────────────────────────
Base.metadata.create_all(bind=engine)
seed()

# ── App setup ─────────────────────────────────────────────────────────────────
app = FastAPI(title="AMS System")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# ── Routers ───────────────────────────────────────────────────────────────────
app.include_router(machines.router)
app.include_router(engineers.router)
app.include_router(projects.router)
app.include_router(tasks.router)


# ══════════════════════════════════════════════════════════════════════════════
#  PAGES
# ══════════════════════════════════════════════════════════════════════════════

@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    return RedirectResponse("/dashboard")


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    robots  = db.query(Machine).filter(Machine.category == "ROBOT").count()
    cnc     = db.query(Machine).filter(Machine.category == "CNC").count()
    laser   = db.query(Machine).filter(Machine.category == "LASER").count()
    cutting = db.query(Machine).filter(Machine.category == "CUTTING").count()

    total_machines   = db.query(Machine).count()
    down_machines    = db.query(Machine).filter(Machine.status == "DOWN").count()
    maint_machines   = db.query(Machine).filter(Machine.status == "MAINTENANCE").count()
    running_machines = db.query(Machine).filter(Machine.status == "RUNNING").count()

    total_engineers  = db.query(Engineer).count()
    open_projects    = db.query(Project).filter(Project.status == "OPEN").count()
    inprog_projects  = db.query(Project).filter(Project.status == "IN_PROGRESS").count()
    total_projects   = db.query(Project).count()

    critical_tasks   = db.query(Task).filter(Task.priority == "CRITICAL", Task.status != "DONE").count()
    todo_tasks       = db.query(Task).filter(Task.status == "TODO").count()
    inprog_tasks     = db.query(Task).filter(Task.status == "IN_PROGRESS").count()

    return templates.TemplateResponse(request=request, name="dashboard.html", context={
        "robots": robots, "cnc": cnc, "laser": laser, "cutting": cutting,
        "total_machines": total_machines, "down_machines": down_machines,
        "maint_machines": maint_machines, "running_machines": running_machines,
        "total_engineers": total_engineers,
        "open_projects": open_projects, "inprog_projects": inprog_projects, "total_projects": total_projects,
        "critical_tasks": critical_tasks, "todo_tasks": todo_tasks, "inprog_tasks": inprog_tasks,
    })


@app.get("/machines-dashboard", response_class=HTMLResponse)
def machines_dashboard(request: Request, db: Session = Depends(get_db)):
    machines_list = db.query(Machine).all()
    return templates.TemplateResponse(request=request, name="machines.html", context={
        "machines": machines_list
    })


@app.get("/engineers-dashboard", response_class=HTMLResponse)
def engineers_dashboard(request: Request, db: Session = Depends(get_db)):
    engineers_list = db.query(Engineer).all()
    return templates.TemplateResponse(request=request, name="engineers.html", context={
        "engineers": engineers_list
    })


@app.get("/projects-dashboard", response_class=HTMLResponse)
def projects_dashboard(request: Request, db: Session = Depends(get_db)):
    projects_list = db.query(Project).all()
    return templates.TemplateResponse(request=request, name="projects.html", context={
        "projects": projects_list
    })


@app.get("/tasks-dashboard", response_class=HTMLResponse)
def tasks_dashboard(request: Request, db: Session = Depends(get_db)):
    tasks_list    = db.query(Task).all()
    machines_list = db.query(Machine).all()
    engineers_list= db.query(Engineer).all()
    projects_list = db.query(Project).all()

    machine_map  = {m.id: m.name for m in machines_list}
    engineer_map = {e.id: e.name for e in engineers_list}
    project_map  = {p.id: p.name for p in projects_list}

    return templates.TemplateResponse(request=request, name="tasks.html", context={
        "tasks": tasks_list,
        "machines": machines_list,
        "engineers": engineers_list,
        "projects": projects_list,
        "machine_map": machine_map,
        "engineer_map": engineer_map,
        "project_map": project_map,
    })


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000)