import bcrypt
 
def encriptar_contrasena(password: str) -> str:
    """Genera un hash seguro de la contraseña"""
    # bcrypt requiere bytes, así que codificamos la password
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    return hashed.decode('utf-8')

def verificar_contrasena(plain_password: str, hashed_password: str) -> bool:
    """Verifica que la contraseña ingresada coincida con el hash almacenado"""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))
