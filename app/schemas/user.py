from pydantic import BaseModel, EmailStr
from typing import Optional
import enum

class UserRole(str, enum.Enum):
    client = "client"
    worker = "worker"
    admin = "admin"

class UserBase(BaseModel):
    email: EmailStr
    role: UserRole

class UserCreate(UserBase):
    password: str
    specialization: Optional[str] = None  
    

class UserOut(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True