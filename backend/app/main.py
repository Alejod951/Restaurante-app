from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.models import pedido, factura, inventario

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Restaurante API",
    description="Sistema de pedidos, facturación e inventario",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.routes import pedidos, facturas, inventario as inventario_routes, pagos

app.include_router(pedidos.router,           prefix="/pedidos",    tags=["Pedidos"])
app.include_router(facturas.router,          prefix="/facturas",   tags=["Facturas"])
app.include_router(inventario_routes.router, prefix="/inventario", tags=["Inventario"])
app.include_router(pagos.router,             prefix="/pagos",      tags=["Pagos"])

@app.get("/")
def root():
    return {"mensaje": "🍽️ Restaurante API funcionando"}
