from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.deps import Base, engine
from app.models import user, order, payment
from app.api import auth, orders, payments, admin, websocket

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Python Backend Project")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(orders.router)
app.include_router(payments.router)
app.include_router(admin.router)
app.include_router(websocket.router)