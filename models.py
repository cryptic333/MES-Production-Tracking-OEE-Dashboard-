from sqlalchemy import Column, Integer, String, Float
from backend.database import Base

class Machine(Base):
    __tablename__ = "machines"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    status = Column(String)  # Running / Idle / Fault


class Production(Base):
    __tablename__ = "production"

    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer)
    good_count = Column(Integer)
    reject_count = Column(Integer)
    runtime = Column(Float)  # minutes
    downtime = Column(Float)  # minutes
