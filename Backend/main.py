# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from db import Base, engine
from routes.usuarios_controller import router as auth_router, router_compat as usuarios_compat_router

# Crear las tablas en la base de datos
# Inicializar la app FastAPI
app = FastAPI(title="SN-52 Backend")

# Configurar CORS para permitir peticiones desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permitir todos los orígenes para probar
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar carpeta para archivos estáticos
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Configurar carpeta de plantillas HTML
templates = Jinja2Templates(directory="templates")

# Incluir routers
app.include_router(auth_router)           # Rutas /auth/...
app.include_router(usuarios_compat_router)  # Rutas /usuarios/... (compatibilidad con correos antiguos)

# Incluir routers de la API
from routes.noticias_controller import router as noticias_router
from routes.comentarios_controller import router as comentarios_router
from routes.imagenes_controller import router as imagenes_router
from routes.notificaciones_controller import router as notificaciones_router
from routes.categoria_controller import router as categorias_router
from routes.roles_controller import router as roles_router

app.include_router(noticias_router)
app.include_router(comentarios_router)
app.include_router(imagenes_router)
app.include_router(notificaciones_router)
app.include_router(categorias_router)
app.include_router(roles_router)

# Crear las tablas en la base de datos (después de importar todos los modelos)
Base.metadata.create_all(bind=engine)

# Ruta raíz de prueba
@app.get("/")
def read_root():
    return {"mensaje": "Backend SN-52 corriendo correctamente 🚀"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
