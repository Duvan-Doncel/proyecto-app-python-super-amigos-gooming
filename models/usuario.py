from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from core.database import Base


class Usuario(Base):
    """Entidad SQLAlchemy que representa la tabla 'usuarios' en MySQL."""
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    telefono = Column(String(20), nullable=True)
    hashed_password = Column(String(255), nullable=False)
    activo = Column(Boolean, default=True)

    mascotas = relationship("Mascota", back_populates="usuario")