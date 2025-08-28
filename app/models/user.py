from sqlalchemy import Column, Integer, String, Boolean, Enum
from sqlalchemy.orm import relationship
from app.deps import Base
import enum

class UserRole(enum.Enum):
    client = "client"
    worker = "worker"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(UserRole), default=UserRole.client, nullable=False)
    specialization = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)

    orders = relationship("Order", back_populates="client", foreign_keys="Order.client_id")
    assigned_orders = relationship("Order", back_populates="worker", foreign_keys="Order.worker_id")