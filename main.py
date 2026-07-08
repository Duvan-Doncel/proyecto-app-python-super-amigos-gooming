from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi
from api.v1.endpoints.api import api_router
from api.v1.auth import router as auth_router
from core.database import Base, engine
from models.usuario import Usuario
from models.categoria import Categoria
from models.producto import Producto
from models.mascota import Mascota
from models.cita import Cita

# Crea las tablas si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Super Amigos Grooming Spa API",
    description="API REST para agenda de citas y tienda de productos para mascotas",
    version="1.0.0",
)


def custom_openapi():
    """Personaliza Swagger para mostrar el botón Authorize y candados en rutas protegidas."""
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Super Amigos Grooming Spa API",
        version="1.0.0",
        description="API REST para agenda de citas y tienda de productos para mascotas",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "Bearer": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "Pega aquí tu token JWT con el formato: Bearer <token>",
        }
    }

    # Aplicar candado a todos los endpoints excepto /auth
    for path, path_item in openapi_schema.get("paths", {}).items():
        if "/auth" not in path:
            for method, operation in path_item.items():
                if method in ["get", "post", "put", "delete", "patch"]:
                    if "security" not in operation:
                        operation["security"] = [{"Bearer": []}]

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi

# Rutas
app.include_router(api_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1/auth", tags=["Auth"])