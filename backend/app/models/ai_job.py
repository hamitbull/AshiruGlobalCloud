from sqlalchemy import Column, Integer, String
from app.database import Base

class AIJob(Base):
    __tablename__ = "ai_jobs"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer)
    user_id = Column(Integer)
    task = Column(String)
    status = Column(String, default="queued")
