from sqlalchemy import Column, Integer, String, ForeignKey, Enum, Float
from sqlalchemy.orm import relationship
from app.deps import Base
import enum

class OrderStatus(enum.Enum):
    pending = "pending"
    accepted = "accepted"
    paid = "paid"
    canceled = "canceled"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, nullable=False)
    specialization = Column(String, nullable=False)  
    price = Column(Float, nullable=False)
    status = Column(Enum(OrderStatus), default=OrderStatus.pending, nullable=False)

    client_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    worker_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    client = relationship("User", back_populates="orders", foreign_keys=[client_id])
    worker = relationship("User", back_populates="assigned_orders", foreign_keys=[worker_id])

    payment = relationship("Payment", back_populates="order", uselist=False)