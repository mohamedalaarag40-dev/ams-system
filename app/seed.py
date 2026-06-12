from app.database import SessionLocal
from app.models import Machine, Engineer

MACHINES = [
    {"name": "ABB OLD CO2",         "code": "ABB_CO2_OLD",  "category": "ROBOT"},
    {"name": "ABB NEW CO2",         "code": "ABB_CO2_NEW",  "category": "ROBOT"},
    {"name": "ABB OLD SPOT",        "code": "ABB_SPOT_OLD", "category": "ROBOT"},
    {"name": "ABB NEW SPOT",        "code": "ABB_SPOT_NEW", "category": "ROBOT"},
    {"name": "KAWASAKI CO2 OLD",    "code": "KAW_CO2_OLD",  "category": "ROBOT"},
    {"name": "KAWASAKI CO2 NEW",    "code": "KAW_CO2_NEW",  "category": "ROBOT"},
    {"name": "BORUNTE",             "code": "BOR_01",       "category": "ROBOT"},
    {"name": "AIM SINGLE HEAD OLD", "code": "AIM_SH_OLD",  "category": "CNC"},
    {"name": "AIM SINGLE HEAD NEW", "code": "AIM_SH_NEW",  "category": "CNC"},
    {"name": "AIM DOUBLE HEAD",     "code": "AIM_DH_01",   "category": "CNC"},
    {"name": "FIBER LASER",         "code": "LASER_01",    "category": "LASER"},
    {"name": "LECTRA",              "code": "CUT_LECTRA",  "category": "CUTTING"},
    {"name": "PARAGON",             "code": "CUT_PARAGON", "category": "CUTTING"},
    {"name": "XLC",                 "code": "CUT_XLC",     "category": "CUTTING"},
]

ENGINEERS = [
    {"name": "Mohamed Adnan",     "department": "Automation", "assigned_area": "Robot, CNC, Laser"},
    {"name": "Abdelrahman Salem", "department": "Automation", "assigned_area": "Cutting"},
    {"name": "Abdullah Tarek",    "department": "Automation", "assigned_area": "Robot, Laser, Cutting"},
]

def seed():
    db = SessionLocal()
    if db.query(Machine).count() == 0:
        for m in MACHINES:
            db.add(Machine(**m, status="RUNNING"))
        db.commit()
    if db.query(Engineer).count() == 0:
        for e in ENGINEERS:
            db.add(Engineer(**e))
        db.commit()
    db.close()