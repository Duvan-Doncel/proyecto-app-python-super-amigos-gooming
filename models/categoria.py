from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from core.database import Base


class Categoria(Base):
    """Entidad SQLAlchemy que representa la tabla 'categorias' en MySQL."""
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(50), unique=True, nullable=False)

    # Relación virtual: una categoría tiene muchos productos
    productos = relationship("Producto", back_populates="categoria")