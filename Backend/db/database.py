# db/database.py - VERSIÓN CORRECTA
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# URL de conexión a tu base MySQL
SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:admin@localhost:3315/sn-52-3147234'

# 1. Primero crear el engine
engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)

# 2. Luego declarar la Base (UNA SOLA VEZ)
Base = declarative_base()

# 3. Finalmente crear SessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()