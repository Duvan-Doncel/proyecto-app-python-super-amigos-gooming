from typing import List
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.producto import ProductoCreate, ProductoUpdate, ProductoOut
from service.producto import ProductoService
from core.security import get_current_active_user

router = APIRouter()

@router.get("/", response_model=List[ProductoOut])
async def obtener_productos(db: Session = Depends(get_db)):
    service = ProductoService(db)
    return service.get_all()

@router.get("/{id}", response_model=ProductoOut)
async def obtener_producto(id: int, db: Session = Depends(get_db)):
    service = ProductoService(db)
    producto = service.get_by_id(id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@router.post("/", response_model=ProductoOut, status_code=status.HTTP_201_CREATED)
async def crear_producto(
    nuevo: ProductoCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    service = ProductoService(db)
    return service.create(nuevo)

@router.put("/{id}", response_model=ProductoOut)
async def actualizar_producto(
    id: int,
    datos: ProductoUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    service = ProductoService(db)
    producto = service.update(id, datos)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def eliminar_producto(
    id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_active_user),
):
    service = ProductoService(db)
    exito = service.delete(id)
    if not exito:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"mensaje": "Producto eliminado correctamente"}
