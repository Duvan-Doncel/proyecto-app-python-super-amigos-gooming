from sqlalchemy import Column, Integer, String, Numeric, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base

class Producto(Base):
    """Entidad SQLAlchemy que representa la tabla 'productos' en MySQL."""
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nombre = Column(String(100), nullable=False, unique=True)
    stock = Column(Integer, nullable=False, default=0)
    precio = Column(Numeric(10, 2), nullable=False)
    activo = Column(Boolean, default=True)  # para el soft delete

    # 1. La Llave Foránea física en MySQL
    categoria_id = Column(Integer, ForeignKey("categorias.id", ondelete="CASCADE"), nullable=False)

    # 2. La Relación Virtual en Python (para navegar entre objetos: producto.categoria.nombre)
    categoria = relationship("Categoria", back_populates="productos")