from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from app.database import Base

class ItemInventario(Base):
    __tablename__ = "inventario"

    id              = Column(Integer, primary_key=True, index=True)
    nombre          = Column(String, nullable=False)
    categoria       = Column(String, nullable=False)
    cantidad        = Column(Float, nullable=False)
    unidad          = Column(String, nullable=False)
    precio_unitario = Column(Float, nullable=False)
    stock_minimo    = Column(Float, default=0)
    actualizado_en  = Column(DateTime, server_default=func.now(), onupdate=func.now())
