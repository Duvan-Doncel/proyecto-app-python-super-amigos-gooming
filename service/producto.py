from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.producto import Producto
from models.categoria import Categoria
from schemas.producto import ProductoCreate, ProductoUpdate


class ProductoService:
    """Agrupa las operaciones CRUD de productos sobre una sesión de BD."""

    def __init__(self, db: Session):
        """Recibe una sesión de SQLAlchemy ya creada por la capa de conexión."""
        self.db = db

    def _validar_categoria(self, categoria_id: int):
        """Método interno auxiliar para verificar si una categoría existe en la BD."""
        categoria_existe = self.db.query(Categoria).filter(Categoria.id == categoria_id).first()
        if not categoria_existe:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Operación inválida: la categoría con ID {categoria_id} no existe.",
            )

    def get_all(self):
        """Devuelve todos los productos activos (no eliminados con soft delete)."""
        return self.db.query(Producto).filter(Producto.activo == True).all()

    def get_by_id(self, producto_id: int):
        """Busca un producto activo por su identificador."""
        return (
            self.db.query(Producto)
            .filter(Producto.id == producto_id, Producto.activo == True)
            .first()
        )

    def get_by_nombre(self, nombre: str):
        """Busca un producto por nombre, sin importar si está activo o no."""
        return self.db.query(Producto).filter(Producto.nombre == nombre).first()

    def create(self, producto_in: ProductoCreate):
        """Crea un nuevo producto, validando reglas de negocio antes de persistir."""

        # Validación: la categoría debe existir
        self._validar_categoria(producto_in.categoria_id)

        # Validación: nombre único
        existente = self.get_by_nombre(producto_in.nombre)
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El nombre del producto ya está registrado",
            )

        # Validación: stock no negativo
        if producto_in.stock < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El stock no puede ser negativo",
            )

        # Validación: precio mínimo
        if producto_in.precio <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El precio debe ser mayor a 0",
            )

        db_producto = Producto(**producto_in.model_dump())
        self.db.add(db_producto)
        self.db.commit()
        self.db.refresh(db_producto)
        return db_producto

    def update(self, producto_id: int, producto_in: ProductoUpdate):
        """Actualiza un producto existente con los campos enviados."""
        db_producto = self.get_by_id(producto_id)
        if not db_producto:
            return None

        update_data = producto_in.model_dump(exclude_unset=True)

        # Validación: si se intenta cambiar la categoría, verificar que exista
        if "categoria_id" in update_data:
            self._validar_categoria(update_data["categoria_id"])

        # Validación: nombre único (si se está cambiando el nombre)
        if "nombre" in update_data:
            existente = self.get_by_nombre(update_data["nombre"])
            if existente and existente.id != producto_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="El nombre del producto ya está registrado",
                )

        # Validación: stock no negativo
        if "stock" in update_data and update_data["stock"] < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El stock no puede ser negativo",
            )

        # Validación: precio mínimo
        if "precio" in update_data and update_data["precio"] <= 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El precio debe ser mayor a 0",
            )

        for key, value in update_data.items():
            setattr(db_producto, key, value)

        self.db.commit()
        self.db.refresh(db_producto)
        return db_producto

    def delete(self, producto_id: int):
        """Realiza un soft delete: marca el producto como inactivo en lugar de borrarlo."""
        db_producto = self.get_by_id(producto_id)
        if not db_producto:
            return False

        db_producto.activo = False
        self.db.commit()
        return True