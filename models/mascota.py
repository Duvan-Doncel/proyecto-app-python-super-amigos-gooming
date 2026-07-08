from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from core.database import Base


class Mascota(Base):
    """Entidad SQLAlchemy que representa la tabla 'mascotas' en MySQL."""
    __tablename__ = "mascotas"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    nombre = Column(String(50), nullable=False)
    especie = Column(String(30), nullable=False)
    raza = Column(String(50), nullable=True)
    edad = Column(Integer, nullable=False)
    activo = Column(Boolean, default=True)

    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    usuario = relationship("Usuario", back_populates="mascotas")

    # Relación virtual: una mascota puede tener muchas citas
    citas = relationship("Cita", back_populates="mascota")