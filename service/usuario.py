from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.usuario import Usuario
from schemas.usuario import UsuarioCreate, UsuarioUpdate


class UsuarioService:
    """Agrupa las operaciones CRUD de usuarios sobre una sesión de BD."""

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        """Devuelve todos los usuarios activos (no eliminados con soft delete)."""
        return self.db.query(Usuario).filter(Usuario.activo == True).all()

    def get_by_id(self, usuario_id: int):
        """Busca un usuario activo por su identificador."""
        return (
            self.db.query(Usuario)
            .filter(Usuario.id == usuario_id, Usuario.activo == True)
            .first()
        )

    def get_by_email(self, email: str):
        """Busca un usuario por email, sin importar si está activo o no."""
        return self.db.query(Usuario).filter(Usuario.email == email).first()

    def create(self, usuario_in: UsuarioCreate):
        """Crea un nuevo usuario, validando que el email no esté registrado."""

        existente = self.get_by_email(usuario_in.email)
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El correo ya está registrado",
            )

        db_usuario = Usuario(**usuario_in.model_dump())
        self.db.add(db_usuario)
        self.db.commit()
        self.db.refresh(db_usuario)
        return db_usuario

    def update(self, usuario_id: int, usuario_in: UsuarioUpdate):
        """Actualiza un usuario existente con los campos enviados."""
        db_usuario = self.get_by_id(usuario_id)
        if not db_usuario:
            return None

        update_data = usuario_in.model_dump(exclude_unset=True)

        # Validación: email único (si se está cambiando el email)
        if "email" in update_data:
            existente = self.get_by_email(update_data["email"])
            if existente and existente.id != usuario_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="El correo ya está registrado",
                )

        for key, value in update_data.items():
            setattr(db_usuario, key, value)

        self.db.commit()
        self.db.refresh(db_usuario)
        return db_usuario

    def delete(self, usuario_id: int):
        """Realiza un soft delete: marca el usuario como inactivo en lugar de borrarlo."""
        db_usuario = self.get_by_id(usuario_id)
        if not db_usuario:
            return False

        db_usuario.activo = False
        self.db.commit()
        return True