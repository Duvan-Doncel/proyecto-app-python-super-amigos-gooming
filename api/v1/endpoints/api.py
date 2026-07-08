from fastapi import APIRouter
from api.v1.endpoints import productos, usuarios, categorias, mascotas, citas

api_router = APIRouter()
api_router.include_router(productos.router, prefix="/productos", tags=["Productos"])
api_router.include_router(usuarios.router, prefix="/usuarios", tags=["Usuarios"])
api_router.include_router(categorias.router, prefix="/categorias", tags=["Categorías"])
api_router.include_router(mascotas.router, prefix="/mascotas", tags=["Mascotas"])
api_router.include_router(citas.router, prefix="/citas", tags=["Citas"])