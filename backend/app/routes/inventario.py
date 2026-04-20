from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.inventario import ItemInventario
from app.schemas.inventario import ItemInventarioCreate, ItemInventarioUpdate, ItemInventarioResponse

router = APIRouter()

@router.get("/", response_model=List[ItemInventarioResponse])
def listar_inventario(db: Session = Depends(get_db)):
    return db.query(ItemInventario).all()

@router.get("/bajo-stock", response_model=List[ItemInventarioResponse])
def items_bajo_stock(db: Session = Depends(get_db)):
    return db.query(ItemInventario).filter(
        ItemInventario.cantidad <= ItemInventario.stock_minimo
    ).all()

@router.get("/{item_id}", response_model=ItemInventarioResponse)
def obtener_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(ItemInventario).filter(ItemInventario.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return item

@router.post("/", response_model=ItemInventarioResponse)
def crear_item(item: ItemInventarioCreate, db: Session = Depends(get_db)):
    nuevo = ItemInventario(**item.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.patch("/{item_id}", response_model=ItemInventarioResponse)
def actualizar_item(item_id: int, data: ItemInventarioUpdate, db: Session = Depends(get_db)):
    item = db.query(ItemInventario).filter(ItemInventario.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    for campo, valor in data.model_dump(exclude_none=True).items():
        setattr(item, campo, valor)
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{item_id}")
def eliminar_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(ItemInventario).filter(ItemInventario.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    db.delete(item)
    db.commit()
    return {"mensaje": "Item eliminado"}
