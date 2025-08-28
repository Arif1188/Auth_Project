from app.models.payment import PaymentStatus
from app.models.order import OrderStatus
from app.models.payment import Payment
from sqlalchemy.orm import Session
from app.models.order import Order

def fake_payment_gateway(amount: float, provider: str = "FakePayme"):
    import random
    if random.choice([True, False]):
        return PaymentStatus.paid
    else:
        return PaymentStatus.canceled

def process_payment(order_id: int, amount: float, db: Session):
    provider = "FakePayme"
    status = fake_payment_gateway(amount, provider)
    payment = Payment(amount=amount, provider=provider, status=status, order_id=order_id)
    db.add(payment)
    order = db.query(Order).filter(Order.id == order_id).first()
    if order:
        order.status = OrderStatus.paid if status == PaymentStatus.paid else OrderStatus.canceled
    db.commit()
    db.refresh(payment)
    return payment