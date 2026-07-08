from pydantic import BaseModel, Field
from datetime import date, time
from typing import Optional
from models.cita import EstadoCita


class CitaBase(BaseModel):
    fecha: date = Field(..., example="2026-07-15")
    hora: time = Field(..., example="14:30:00")
    servicio: str = Field(..., min_length=3, max_length=100, example="Baño y corte")
    mascota_id: int = Field(..., example=1)


class CitaCreate(CitaBase):
    pass


class CitaUpdate(BaseModel):
    fecha: Optional[date] = None
    hora: Optional[time] = None
    servicio: Optional[str] = Field(None, min_length=3, max_length=100)
    mascota_id: Optional[int] = None
    estado: Optional[EstadoCita] = None


class CitaOut(CitaBase):
    id: int
    estado: EstadoCita
    class Config:
        from_attributes = True