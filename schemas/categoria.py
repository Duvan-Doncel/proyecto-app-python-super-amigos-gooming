from pydantic import BaseModel, Field
from typing import Optional

class CategoriaBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50, example="Antipulgas")

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=3, max_length=50)

class CategoriaOut(CategoriaBase):
    id: int
    class Config:
        from_attributes = True