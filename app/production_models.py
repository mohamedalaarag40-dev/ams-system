
# === AMS V2 ADDITIONAL MODELS ===

from sqlalchemy import Float

class ProductionRecord(Base):
    __tablename__ = "production_records"
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer)
    production_date = Column(String)
    target_qty = Column(Integer, default=0)
    actual_qty = Column(Integer, default=0)
    downtime_minutes = Column(Integer, default=0)
    efficiency = Column(Float, default=0)

class MaintenanceRecord(Base):
    __tablename__ = "maintenance_records"
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer)
    maintenance_type = Column(String)
    planned_date = Column(String)
    completed_date = Column(String)
    status = Column(String, default="OPEN")

class BreakdownRecord(Base):
    __tablename__ = "breakdown_records"
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer)
    breakdown_date = Column(String)
    resolution_date = Column(String)
    root_cause = Column(Text)
    action_taken = Column(Text)

class Milestone(Base):
    __tablename__ = "milestones"
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer)
    title = Column(String)
    target_date = Column(String)
    status = Column(String, default="OPEN")
