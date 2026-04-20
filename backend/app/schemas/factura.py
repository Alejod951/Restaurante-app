from pydantic import BaseModel
from typing import List
from datetime import datetime

class FacturaCreate(BaseModel):
    pedido_id: int
    mesa: int
    items: List[dict]
    subtotal: float
    impuesto: float
    total: float
    metodo_pago: str = "EFECTIVO"

class FacturaResponse(BaseModel):
    id: int
    pedido_id: int
    mesa: int
    items: list
    subtotal: float
    impuesto: float
    total: float
    metodo_pago: str
    creado_en: datetime

    class Config:
        from_attributes = True
