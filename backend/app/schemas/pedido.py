from pydantic import BaseModel
from typing import List
from datetime import datetime

class ItemPedido(BaseModel):
    nombre: str
    cantidad: int
    precio: float

class PedidoCreate(BaseModel):
    mesa: int
    items: List[ItemPedido]
    total: float

class PedidoUpdate(BaseModel):
    estado: str

class PedidoResponse(BaseModel):
    id: int
    mesa: int
    items: list
    total: float
    estado: str
    creado_en: datetime

    class Config:
        from_attributes = True