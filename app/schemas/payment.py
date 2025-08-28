from pydantic import BaseModel
from typing import Optional
import enum

class PaymentStatus(str, enum.Enum):
    pending = "pending"
    paid = "paid"
    canceled = "canceled"

class PaymentBase(BaseModel):
    amount: float
    provider: str

class PaymentCreate(PaymentBase):
    order_id: int

class PaymentOut(PaymentBase):
    id: int
    status: PaymentStatus
    order_id: int

    class Config:
        orm_mode = True