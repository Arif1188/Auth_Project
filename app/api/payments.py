from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.deps import get_db
from app.services.payment import process_payment
from app.schemas.payment import PaymentCreate, PaymentOut
from app.models.payment import Payment
from app.core.roles import require_role
from app.models.user import UserRole

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("/", response_model=PaymentOut)
def pay(payment_in: PaymentCreate, db: Session = Depends(get_db), current_user=Depends(require_role(UserRole.client))):
    payment = process_payment(payment_in.order_id, payment_in.amount, db)
    return payment