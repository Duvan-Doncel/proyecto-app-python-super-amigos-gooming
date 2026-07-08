from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.cita import Cita, EstadoCita
from models.mascota import Mascota
from schemas.cita import CitaCreate, CitaUpdate


class CitaService:
    """Agrupa las operaciones CRUD de citas sobre una sesión de BD."""

    def __init__(self, db: Session):
        self.db = db

    def _validar_mascota(self, mascota_id: int):
        """Verifica que la mascota exista y esté activa antes de agendarle una cita."""
        mascota_existe = (
            self.db.query(Mascota)
            .filter(Mascota.id == mascota_id, Mascota.activo == True)
            .first()
        )
        if not mascota_existe:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Operación inválida: la mascota con ID {mascota_id} no existe.",
            )

    def get_all(self):
        """Devuelve todas las citas registradas."""
        return self.db.query(Cita).all()

    def get_by_id(self, cita_id: int):
        """Busca una cita por su identificador."""
        return self.db.query(Cita).filter(Cita.id == cita_id).first()

    def get_by_mascota(self, mascota_id: int):
        """Devuelve todas las citas de una mascota específica."""
        return self.db.query(Cita).filter(Cita.mascota_id == mascota_id).all()

    def create(self, cita_in: CitaCreate):
        """Crea una nueva cita, validando que la mascota exista. Arranca en estado 'pendiente'."""
        self._validar_mascota(cita_in.mascota_id)

        db_cita = Cita(**cita_in.model_dump())  # estado queda en PENDIENTE por el default del modelo
        self.db.add(db_cita)
        self.db.commit()
        self.db.refresh(db_cita)
        return db_cita

    def update(self, cita_id: int, cita_in: CitaUpdate):
        """Actualiza una cita existente. Aquí es donde se confirma o cancela una cita."""
        db_cita = self.get_by_id(cita_id)
        if not db_cita:
            return None

        update_data = cita_in.model_dump(exclude_unset=True)

        if "mascota_id" in update_data:
            self._validar_mascota(update_data["mascota_id"])

        # Regla especial: una cita cancelada no se puede volver a confirmar
        if db_cita.estado == EstadoCita.CANCELADA and "estado" in update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No se puede modificar una cita que ya fue cancelada",
            )

        for key, value in update_data.items():
            setattr(db_cita, key, value)

        self.db.commit()
        self.db.refresh(db_cita)
        return db_cita

    def delete(self, cita_id: int):
        """Cancela una cita (no la borra físicamente, solo cambia su estado)."""
        db_cita = self.get_by_id(cita_id)
        if not db_cita:
            return False

        db_cita.estado = EstadoCita.CANCELADA
        self.db.commit()
        return True