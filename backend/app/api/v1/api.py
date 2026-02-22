from fastapi import APIRouter
from app.api.v1.endpoints import auth, cloud, ai, payments

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(cloud.router)
api_router.include_router(ai.router)
api_router.include_router(payments.router)
