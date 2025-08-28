from pydantic import BaseModel
from typing import Optional
import enum

class OrderStatus(str, enum.Enum):
    pending = "pending"
    accepted = "accepted"
    paid = "paid"
    canceled = "canceled"

class OrderBase(BaseModel):
    description: str
    specialization: str
    price: float

class OrderCreate(OrderBase):
    pass

class OrderUpdate(BaseModel):
    status: Optional[OrderStatus]
    worker_id: Optional[int]

class OrderOut(OrderBase):
    id: int
    status: OrderStatus
    client_id: int
    worker_id: Optional[int]

    class Config:
        orm_mode = True