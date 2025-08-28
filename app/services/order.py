from app.models.order import Order, OrderStatus
from sqlalchemy.orm import Session

def create_order(db: Session, client_id: int, description: str, specialization: str, price: float):
    order = Order(
        client_id=client_id,
        description=description,
        specialization=specialization,
        price=price,
        status=OrderStatus.pending
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

def get_orders_for_client(db: Session, client_id: int):
    return db.query(Order).filter(Order.client_id == client_id).all()

def get_orders_for_worker(db: Session, worker_id: int, specialization: str):
    return db.query(Order).filter(
        Order.specialization == specialization,
        Order.worker_id == worker_id
    ).all()

def get_all_orders(db: Session):
    return db.query(Order).all()