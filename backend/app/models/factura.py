from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class Factura(Base):
    __tablename__ = "facturas"

    id           = Column(Integer, primary_key=True, index=True)
    pedido_id    = Column(Integer, ForeignKey("pedidos.id"), nullable=False)
    mesa         = Column(Integer, nullable=False)
    items        = Column(JSON, nullable=False)
    subtotal     = Column(Float, nullable=False)
    impuesto     = Column(Float, nullable=False)
    total        = Column(Float, nullable=False)
    metodo_pago  = Column(String, default="EFECTIVO")
    creado_en    = Column(DateTime, server_default=func.now())
