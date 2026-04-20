from fastapi import APIRouter

router = APIRouter()

@router.post("/generar-qr")
def generar_qr(data: dict):
    return {"mensaje": "QR generado", "data": data}