from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.deps import get_db
from app.models.order import Order, OrderStatus
from app.schemas.order import OrderCreate, OrderOut, OrderUpdate
from app.core.roles import require_role, require_any_role
from app.models.user import UserRole
from app.services.order import create_order, get_orders_for_client, get_orders_for_worker, get_all_orders

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=OrderOut)
def create_new_order(
    order_in: OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role(UserRole.client))
):
    order = create_order(db, client_id=current_user.id, description=order_in.description, specialization=order_in.specialization, price=order_in.price)
    return order

@router.get("/me", response_model=List[OrderOut])
def my_orders(db: Session = Depends(get_db), current_user=Depends(require_role(UserRole.client))):
    orders = get_orders_for_client(db, client_id=current_user.id)
    return orders

@router.get("/worker", response_model=List[OrderOut])
def worker_orders(db: Session = Depends(get_db), current_user=Depends(require_role(UserRole.worker))):
    orders = get_orders_for_worker(db, worker_id=current_user.id, specialization=current_user.specialization)
    return orders

@router.get("/all", response_model=List[OrderOut])
def all_orders(db: Session = Depends(get_db), current_user=Depends(require_role(UserRole.admin))):
    return get_all_orders(db)