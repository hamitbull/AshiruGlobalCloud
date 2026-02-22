from fastapi import APIRouter
from app.core.payments import initiate_payment

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/initiate")
def pay(amount: float):
    return initiate_payment(amount)
