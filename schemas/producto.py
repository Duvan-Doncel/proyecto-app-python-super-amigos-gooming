from pydantic import BaseModel, Field
from typing import Optional

class ProductoBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100, example="Antipulgas Frontline")
    stock: int = Field(..., ge=0, example=20)
    precio: float = Field(..., ge=0, example=35000.0)
    categoria_id: int = Field(..., example=1)  # FK: a qué categoría pertenece el producto

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=3, max_length=100)
    stock: Optional[int] = Field(None, ge=0)
    precio: Optional[float] = Field(None, ge=0)
    categoria_id: Optional[int] = None

class ProductoOut(ProductoBase):
    id: int
    class Config:
        from_attributes = True