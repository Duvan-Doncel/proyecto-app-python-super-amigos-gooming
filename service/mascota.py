from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.mascota import Mascota
from models.usuario import Usuario
from schemas.mascota import MascotaCreate, MascotaUpdate


class MascotaService:
    """Agrupa las operaciones CRUD de mascotas sobre una sesión de BD."""

    def __init__(self, db: Session):
        self.db = db

    def _validar_usuario(self, usuario_id: int):
        """Verifica que el usuario (dueño) exista y esté activo antes de asignarle una mascota."""
        usuario_existe = (
            self.db.query(Usuario)
            .filter(Usuario.id == usuario_id, Usuario.activo == True)
            .first()
        )
        if not usuario_existe:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Operación inválida: el usuario con ID {usuario_id} no existe.",
            )

    def get_all(self):
        """Devuelve todas las mascotas activas."""
        return self.db.query(Mascota).filter(Mascota.activo == True).all()

    def get_by_id(self, mascota_id: int):
        """Busca una mascota activa por su identificador."""
        return (
            self.db.query(Mascota)
            .filter(Mascota.id == mascota_id, Mascota.activo == True)
            .first()
        )

    def get_by_usuario(self, usuario_id: int):
        """Devuelve todas las mascotas activas de un usuario específico."""
        return (
            self.db.query(Mascota)
            .filter(Mascota.usuario_id == usuario_id, Mascota.activo == True)
            .all()
        )

    def create(self, mascota_in: MascotaCreate):
        """Crea una nueva mascota, validando que el dueño exista."""
        self._validar_usuario(mascota_in.usuario_id)

        db_mascota = Mascota(**mascota_in.model_dump())
        self.db.add(db_mascota)
        self.db.commit()
        self.db.refresh(db_mascota)
        return db_mascota

    def update(self, mascota_id: int, mascota_in: MascotaUpdate):
        """Actualiza una mascota existente con los campos enviados."""
        db_mascota = self.get_by_id(mascota_id)
        if not db_mascota:
            return None

        update_data = mascota_in.model_dump(exclude_unset=True)

        if "usuario_id" in update_data:
            self._validar_usuario(update_data["usuario_id"])

        for key, value in update_data.items():
            setattr(db_mascota, key, value)

        self.db.commit()
        self.db.refresh(db_mascota)
        return db_mascota

    def delete(self, mascota_id: int):
        """Realiza un soft delete: marca la mascota como inactiva."""
        db_mascota = self.get_by_id(mascota_id)
        if not db_mascota:
            return False

        db_mascota.activo = False
        self.db.commit()
        return True