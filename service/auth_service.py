from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.usuario import Usuario
from schemas.usuario import UsuarioCreate
from core.security import hash_password, verify_password


class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def registrar_usuario(self, usuario_in: UsuarioCreate):
        """Valida que el email no exista y guarda el usuario con la contraseña hasheada."""
        existe_email = self.db.query(Usuario).filter(Usuario.email == usuario_in.email).first()
        if existe_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El correo electrónico ya está registrado."
            )

        password_segura = hash_password(usuario_in.password)
        nuevo_usuario = Usuario(
            nombre=usuario_in.nombre,
            email=usuario_in.email,
            telefono=usuario_in.telefono,
            hashed_password=password_segura
        )
        self.db.add(nuevo_usuario)
        self.db.commit()
        self.db.refresh(nuevo_usuario)
        return nuevo_usuario

    def autenticar_usuario(self, email: str, password_plana: str):
        """Busca el usuario por email y verifica la contraseña."""
        usuario = self.db.query(Usuario).filter(Usuario.email == email).first()
        if not usuario:
            return False
        if not verify_password(password_plana, usuario.hashed_password):
            return False
        return usuario