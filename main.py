from fastapi import FastAPI
from backend.database import engine, SessionLocal
from backend import models, schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI()



# Create Machine
@app.post("/machines/")
def create_machine(machine: schemas.MachineCreate):
    db = SessionLocal()
    db_machine = models.Machine(**machine.dict())
    db.add(db_machine)
    db.commit()
    db.refresh(db_machine)
    return db_machine


# Get Machines
@app.get("/machines/")
def get_machines():
    db = SessionLocal()
    return db.query(models.Machine).all()


# Add Production Data
@app.post("/production/")
def add_production(data: schemas.ProductionCreate):
    db = SessionLocal()
    record = models.Production(**data.dict())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

#Python
@app.get("/production/")
def get_production():
    db = SessionLocal()
    return db.query(models.Production).all()

# OEE Calculation
@app.get("/oee/")
def calculate_oee():
    db = SessionLocal()
    records = db.query(models.Production).all()

    total_runtime = sum(r.runtime for r in records)
    total_downtime = sum(r.downtime for r in records)
    total_good = sum(r.good_count for r in records)
    total_reject = sum(r.reject_count for r in records)

    if total_runtime + total_downtime == 0:
        return {"OEE": 0}

    availability = total_runtime / (total_runtime + total_downtime)

    if total_runtime == 0:
        performance = 0
    else:
        performance = total_good / total_runtime

    total = total_good + total_reject
    quality = total_good / total if total else 0

    oee = availability * performance * quality

    return {
        "Availability": availability,
        "Performance": performance,
        "Quality": quality,
        "OEE": oee
    }
