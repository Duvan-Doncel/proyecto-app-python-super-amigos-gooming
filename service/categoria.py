from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.categoria import Categoria
from schemas.categoria import CategoriaCreate, CategoriaUpdate


class CategoriaService:
    """Agrupa las operaciones CRUD de categorías sobre una sesión de BD."""

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        """Devuelve todas las categorías registradas."""
        return self.db.query(Categoria).all()

    def get_by_id(self, categoria_id: int):
        """Busca una categoría por su identificador."""
        return self.db.query(Categoria).filter(Categoria.id == categoria_id).first()

    def get_by_nombre(self, nombre: str):
        """Busca una categoría por nombre."""
        return self.db.query(Categoria).filter(Categoria.nombre == nombre).first()

    def create(self, categoria_in: CategoriaCreate):
        """Crea una nueva categoría, validando que el nombre no exista ya."""
        existente = self.get_by_nombre(categoria_in.nombre)
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ya existe una categoría con ese nombre",
            )

        db_categoria = Categoria(**categoria_in.model_dump())
        self.db.add(db_categoria)
        self.db.commit()
        self.db.refresh(db_categoria)
        return db_categoria

    def update(self, categoria_id: int, categoria_in: CategoriaUpdate):
        """Actualiza una categoría existente."""
        db_categoria = self.get_by_id(categoria_id)
        if not db_categoria:
            return None

        update_data = categoria_in.model_dump(exclude_unset=True)

        if "nombre" in update_data:
            existente = self.get_by_nombre(update_data["nombre"])
            if existente and existente.id != categoria_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Ya existe una categoría con ese nombre",
                )

        for key, value in update_data.items():
            setattr(db_categoria, key, value)

        self.db.commit()
        self.db.refresh(db_categoria)
        return db_categoria

    def delete(self, categoria_id: int):
        """Elimina físicamente una categoría (no usamos soft delete aquí)."""
        db_categoria = self.get_by_id(categoria_id)
        if not db_categoria:
            return False

        self.db.delete(db_categoria)
        self.db.commit()
        return True