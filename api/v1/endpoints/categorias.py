from typing import List
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.categoria import CategoriaCreate, CategoriaUpdate, CategoriaOut
from service.categoria import CategoriaService

router = APIRouter()


@router.get("/", response_model=List[CategoriaOut])
async def obtener_categorias(db: Session = Depends(get_db)):
    """Devuelve la lista completa de categorías."""
    service = CategoriaService(db)
    return service.get_all()


@router.get("/{id}", response_model=CategoriaOut)
async def obtener_categoria(id: int, db: Session = Depends(get_db)):
    """Busca una categoría específica por su ID."""
    service = CategoriaService(db)
    categoria = service.get_by_id(id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria


@router.post("/", response_model=CategoriaOut, status_code=status.HTTP_201_CREATED)
async def crear_categoria(nueva: CategoriaCreate, db: Session = Depends(get_db)):
    """Crea una nueva categoría, validando nombre único."""
    service = CategoriaService(db)
    return service.create(nueva)


@router.put("/{id}", response_model=CategoriaOut)
async def actualizar_categoria(id: int, datos: CategoriaUpdate, db: Session = Depends(get_db)):
    """Actualiza una categoría existente."""
    service = CategoriaService(db)
    categoria = service.update(id, datos)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria


@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def eliminar_categoria(id: int, db: Session = Depends(get_db)):
    """Elimina una categoría (borrado físico, con cascada en sus productos)."""
    service = CategoriaService(db)
    exito = service.delete(id)
    if not exito:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return {"mensaje": "Categoría eliminada correctamente"}