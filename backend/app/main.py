from fastapi import FastAPI
from app.database import Base, engine
from app.api.v1.api import api_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ashiru Global Cloud", version="1.0")

app.include_router(api_router)

@app.get("/")
def root():
    return {"company": "Ashiru Global Cloud", "status": "PRODUCTION READY"}
