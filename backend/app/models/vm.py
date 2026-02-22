from sqlalchemy import Column, Integer, String
from app.database import Base

class VM(Base):
    __tablename__ = "vms"
    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer)
    user_id = Column(Integer)
    name = Column(String)
    cpu = Column(Integer)
    ram = Column(Integer)
    storage = Column(Integer)
    status = Column(String, default="stopped")
