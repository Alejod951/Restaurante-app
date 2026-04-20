from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ItemInventarioCreate(BaseModel):
    nombre: str
    categoria: str
    cantidad: float
    unidad: str
    precio_unitario: float
    stock_minimo: float = 0

class ItemInventarioUpdate(BaseModel):
    nombre: Optional[str] = None
    categoria: Optional[str] = None
    cantidad: Optional[float] = None
    unidad: Optional[str] = None
    precio_unitario: Optional[float] = None
    stock_minimo: Optional[float] = None

class ItemInventarioResponse(BaseModel):
    id: int
    nombre: str
    categoria: str
    cantidad: float
    unidad: str
    precio_unitario: float
    stock_minimo: float
    actualizado_en: datetime

    class Config:
        from_attributes = True
