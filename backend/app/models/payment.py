from sqlalchemy import Column, Integer, Float, String
from app.database import Base

class Payment(Base):
    __tablename__ = "payments"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer)
    user_id = Column(Integer)
    amount = Column(Float)
    status = Column(String)
    reference = Column(String)
