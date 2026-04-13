from pydantic import BaseModel

class MachineCreate(BaseModel):
    name: str
    status: str


class ProductionCreate(BaseModel):
    machine_id: int
    good_count: int
    reject_count: int
    runtime: float
    downtime: float
