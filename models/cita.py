import enum
from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey, Enum
from sqlalchemy.orm import relationship
from core.database import Base


class EstadoCita(str, enum.Enum):
    """Estados posibles de una cita."""
    PENDIENTE = "pendiente"
    CONFIRMADA = "confirmada"
    CANCELADA = "cancelada"


class Cita(Base):
    """Entidad SQLAlchemy que representa la tabla 'citas' en MySQL."""
    __tablename__ = "citas"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    fecha = Column(Date, nullable=False)
    hora = Column(Time, nullable=False)
    servicio = Column(String(100), nullable=False)  # ej: "Baño y corte", "Corte de uñas"
    estado = Column(Enum(EstadoCita), default=EstadoCita.PENDIENTE, nullable=False)

    # 1. Llave foránea física: cada cita pertenece a una mascota
    mascota_id = Column(Integer, ForeignKey("mascotas.id", ondelete="CASCADE"), nullable=False)

    # 2. Relación virtual: para navegar cita.mascota.nombre
    mascota = relationship("Mascota", back_populates="citas")