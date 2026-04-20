from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.factura import Factura
from app.models.pedido import Pedido
from app.schemas.factura import FacturaCreate, FacturaResponse

router = APIRouter()

@router.get("/", response_model=List[FacturaResponse])
def listar_facturas(db: Session = Depends(get_db)):
    return db.query(Factura).order_by(Factura.creado_en.desc()).all()

@router.get("/{factura_id}", response_model=FacturaResponse)
def obtener_factura(factura_id: int, db: Session = Depends(get_db)):
    factura = db.query(Factura).filter(Factura.id == factura_id).first()
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return factura

@router.post("/", response_model=FacturaResponse)
def crear_factura(factura: FacturaCreate, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == factura.pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    nueva = Factura(
        pedido_id=factura.pedido_id,
        mesa=factura.mesa,
        items=factura.items,
        subtotal=factura.subtotal,
        impuesto=factura.impuesto,
        total=factura.total,
        metodo_pago=factura.metodo_pago,
    )
    db.add(nueva)

    pedido.estado = "PAGADO"
    db.commit()
    db.refresh(nueva)
    return nueva

@router.delete("/{factura_id}")
def eliminar_factura(factura_id: int, db: Session = Depends(get_db)):
    factura = db.query(Factura).filter(Factura.id == factura_id).first()
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    db.delete(factura)
    db.commit()
    return {"mensaje": "Factura eliminada"}
