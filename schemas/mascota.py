from pydantic import BaseModel, Field
from typing import Optional

class MascotaBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=50, example="Firulais")
    especie: str = Field(..., min_length=3, max_length=30, example="Perro")
    raza: Optional[str] = Field(None, max_length=50, example="Labrador")
    edad: int = Field(..., ge=0, le=30, example=3)
    usuario_id: int = Field(..., example=1)  # FK: a qué dueño pertenece

class MascotaCreate(MascotaBase):
    pass

class MascotaUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2, max_length=50)
    especie: Optional[str] = Field(None, min_length=3, max_length=30)
    raza: Optional[str] = Field(None, max_length=50)
    edad: Optional[int] = Field(None, ge=0, le=30)
    usuario_id: Optional[int] = None

class MascotaOut(MascotaBase):
    id: int
    class Config:
        from_attributes = True