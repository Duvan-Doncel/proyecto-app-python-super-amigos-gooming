import os
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Cargar las variables del archivo .env para que estén disponibles en os.getenv.
load_dotenv()

# 2. Obtener las credenciales y datos de conexión desde el entorno.
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD"))  # Escapamos caracteres especiales como el "*"
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# 3. Construir la URL de conexión en el formato que entiende SQLAlchemy.
# mysql+pymysql indica el dialecto MySQL y el driver PyMySQL.
SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# 4. Crear el engine, que centraliza la comunicación con la base de datos.
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 5. Configurar el generador de sesiones. Cada instancia de SessionLocal
#    representa una sesión de trabajo independiente sobre la base de datos.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 6. Base será la clase padre de los modelos declarativos de SQLAlchemy.
Base = declarative_base()


def get_db():
    """Provee una sesión de base de datos y garantiza su cierre.

    Esta función se usa normalmente como dependencia en FastAPI. Abre una
    sesión al inicio de la solicitud, la entrega al endpoint con yield y la
    cierra siempre al finalizar, incluso si ocurre un error.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()