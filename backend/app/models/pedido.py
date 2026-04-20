
from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base

class Pedido(Base):
    __tablename__ = "pedidos"

    id         = Column(Integer, primary_key=True, index=True)
    mesa       = Column(Integer, nullable=False)
    items      = Column(JSON, nullable=False)
    total      = Column(Float, nullable=False)
    estado     = Column(String, default="PENDIENTE")
    creado_en  = Column(DateTime, server_default=func.now())
    updated_en = Column(DateTime, onupdate=func.now())