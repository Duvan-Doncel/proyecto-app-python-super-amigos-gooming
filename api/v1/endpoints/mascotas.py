from typing import List
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.mascota import MascotaCreate, MascotaUpdate, MascotaOut
from service.mascota import MascotaService

router = APIRouter()


@router.get("/", response_model=List[MascotaOut])
async def obtener_mascotas(db: Session = Depends(get_db)):
    """Devuelve la lista de mascotas activas."""
    service = MascotaService(db)
    return service.get_all()


@router.get("/{id}", response_model=MascotaOut)
async def obtener_mascota(id: int, db: Session = Depends(get_db)):
    """Busca una mascota específica por su ID."""
    service = MascotaService(db)
    mascota = service.get_by_id(id)
    if not mascota:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return mascota


@router.get("/usuario/{usuario_id}", response_model=List[MascotaOut])
async def obtener_mascotas_por_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Devuelve todas las mascotas de un usuario (dueño) específico."""
    service = MascotaService(db)
    return service.get_by_usuario(usuario_id)


@router.post("/", response_model=MascotaOut, status_code=status.HTTP_201_CREATED)
async def crear_mascota(nueva: MascotaCreate, db: Session = Depends(get_db)):
    """Crea una nueva mascota, validando que el dueño exista."""
    service = MascotaService(db)
    return service.create(nueva)


@router.put("/{id}", response_model=MascotaOut)
async def actualizar_mascota(id: int, datos: MascotaUpdate, db: Session = Depends(get_db)):
    """Actualiza parcialmente una mascota existente."""
    service = MascotaService(db)
    mascota = service.update(id, datos)
    if not mascota:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return mascota


@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def eliminar_mascota(id: int, db: Session = Depends(get_db)):
    """Elimina (soft delete) una mascota: la marca como inactiva."""
    service = MascotaService(db)
    exito = service.delete(id)
    if not exito:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return {"mensaje": "Mascota eliminada correctamente"}