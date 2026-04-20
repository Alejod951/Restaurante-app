from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.pedido import Pedido
from app.schemas.pedido import PedidoCreate, PedidoUpdate, PedidoResponse

router = APIRouter()

# ── WebSocket gestor ────────────────────────────────
class GestorConexiones:
    def __init__(self):
        self.conexiones_activas: List[WebSocket] = []

    async def conectar(self, websocket: WebSocket):
        await websocket.accept()
        self.conexiones_activas.append(websocket)

    def desconectar(self, websocket: WebSocket):
        self.conexiones_activas.remove(websocket)

    async def broadcast(self, mensaje: dict):
        for conexion in self.conexiones_activas:
            await conexion.send_json(mensaje)

gestor = GestorConexiones()

# ── WebSocket tiempo real ───────────────────────────
@router.websocket("/ws")
async def websocket_pedidos(websocket: WebSocket):
    await gestor.conectar(websocket)
    try:
        while True:
            data = await websocket.receive_json()
            await gestor.broadcast(data)
    except WebSocketDisconnect:
        gestor.desconectar(websocket)

# ── REST Endpoints ──────────────────────────────────

@router.get("/", response_model=List[PedidoResponse])
def listar_pedidos(db: Session = Depends(get_db)):
    return db.query(Pedido).all()

@router.get("/activos", response_model=List[PedidoResponse])
def pedidos_activos(db: Session = Depends(get_db)):
    return db.query(Pedido).filter(
        Pedido.estado.in_(["PENDIENTE", "EN_PREPARACION"])
    ).all()

@router.post("/", response_model=PedidoResponse)
async def crear_pedido(pedido: PedidoCreate, db: Session = Depends(get_db)):
    nuevo = Pedido(
        mesa=pedido.mesa,
        items=[item.dict() for item in pedido.items],
        total=pedido.total,
        estado="PENDIENTE"
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)

    await gestor.broadcast({
        "tipo": "nuevo_pedido",
        "id": nuevo.id,
        "mesa": nuevo.mesa,
        "items": nuevo.items,
        "total": nuevo.total,
        "estado": nuevo.estado
    })

    return nuevo

@router.patch("/{pedido_id}/estado", response_model=PedidoResponse)
async def actualizar_estado(
    pedido_id: int,
    data: PedidoUpdate,
    db: Session = Depends(get_db)
):
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")

    pedido.estado = data.estado
    db.commit()
    db.refresh(pedido)

    await gestor.broadcast({
        "tipo": "estado_actualizado",
        "id": pedido.id,
        "mesa": pedido.mesa,
        "estado": pedido.estado
    })

    return pedido

@router.delete("/{pedido_id}")
def eliminar_pedido(pedido_id: int, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    db.delete(pedido)
    db.commit()
    return {"mensaje": "Pedido eliminado"}