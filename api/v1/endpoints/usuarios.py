from typing import List
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.usuario import UsuarioCreate, UsuarioUpdate, UsuarioOut
from service.usuario import UsuarioService

router = APIRouter()


@router.get("/", response_model=List[UsuarioOut])
async def obtener_usuarios(db: Session = Depends(get_db)):
    """Devuelve la lista de usuarios activos."""
    service = UsuarioService(db)
    return service.get_all()


@router.get("/{id}", response_model=UsuarioOut)
async def obtener_usuario(id: int, db: Session = Depends(get_db)):
    """Busca un usuario específico por su ID."""
    service = UsuarioService(db)
    usuario = service.get_by_id(id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@router.post("/", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
async def crear_usuario(nuevo: UsuarioCreate, db: Session = Depends(get_db)):
    """Crea un nuevo usuario, validando email único en el service."""
    service = UsuarioService(db)
    return service.create(nuevo)


@router.put("/{id}", response_model=UsuarioOut)
async def actualizar_usuario(id: int, datos: UsuarioUpdate, db: Session = Depends(get_db)):
    """Actualiza parcialmente un usuario existente."""
    service = UsuarioService(db)
    usuario = service.update(id, datos)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def eliminar_usuario(id: int, db: Session = Depends(get_db)):
    """Elimina (soft delete) un usuario: lo marca como inactivo."""
    service = UsuarioService(db)
    exito = service.delete(id)
    if not exito:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"mensaje": "Usuario eliminado correctamente"}