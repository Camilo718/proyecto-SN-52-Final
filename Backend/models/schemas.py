from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UsuarioBase(BaseModel):
    email: EmailStr
    nombre: str
    activo: bool = True

class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioOut(BaseModel):
    id: int
    nombre: str
    apellidos: str
    correo: EmailStr
    foto: Optional[str] = None
    rol_id: int

    class Config:
        from_attributes = True  # Reemplaza orm_mode en Pydantic v2

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    usuario: Optional[UsuarioOut] = None

class RecuperarPasswordRequest(BaseModel):
    email: EmailStr