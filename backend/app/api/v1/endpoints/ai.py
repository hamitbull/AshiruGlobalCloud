from fastapi import APIRouter
from app.core.gpu_engine import submit_training

router = APIRouter(prefix="/ai", tags=["AI"])

@router.post("/train")
def train(task: str):
    return submit_training(task)
