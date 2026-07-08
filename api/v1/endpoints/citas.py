from typing import List
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.cita import CitaCreate, CitaUpdate, CitaOut
from service.cita import CitaService

router = APIRouter()


@router.get("/", response_model=List[CitaOut])
async def obtener_citas(db: Session = Depends(get_db)):
    """Devuelve la lista completa de citas."""
    service = CitaService(db)
    return service.get_all()


@router.get("/{id}", response_model=CitaOut)
async def obtener_cita(id: int, db: Session = Depends(get_db)):
    """Busca una cita específica por su ID."""
    service = CitaService(db)
    cita = service.get_by_id(id)
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return cita


@router.get("/mascota/{mascota_id}", response_model=List[CitaOut])
async def obtener_citas_por_mascota(mascota_id: int, db: Session = Depends(get_db)):
    """Devuelve todas las citas agendadas para una mascota específica."""
    service = CitaService(db)
    return service.get_by_mascota(mascota_id)


@router.post("/", response_model=CitaOut, status_code=status.HTTP_201_CREATED)
async def crear_cita(nueva: CitaCreate, db: Session = Depends(get_db)):
    """Agenda una nueva cita, validando que la mascota exista. Queda en estado pendiente."""
    service = CitaService(db)
    return service.create(nueva)


@router.put("/{id}", response_model=CitaOut)
async def actualizar_cita(id: int, datos: CitaUpdate, db: Session = Depends(get_db)):
    """Actualiza una cita: reprogramar fecha/hora, cambiar servicio, o confirmar/cancelar estado."""
    service = CitaService(db)
    cita = service.update(id, datos)
    if not cita:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return cita


@router.delete("/{id}", status_code=status.HTTP_200_OK)
async def cancelar_cita(id: int, db: Session = Depends(get_db)):
    """Cancela una cita (cambia su estado a 'cancelada', no la borra físicamente)."""
    service = CitaService(db)
    exito = service.delete(id)
    if not exito:
        raise HTTPException(status_code=404, detail="Cita no encontrada")
    return {"mensaje": "Cita cancelada correctamente"}