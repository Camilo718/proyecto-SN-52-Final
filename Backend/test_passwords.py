from security.passwords import encriptar_contrasena

try:
    pwd = "password123"
    print(f"Testing hashing with: {pwd}")
    print(f"Length: {len(pwd)}")
    hashed = encriptar_contrasena(pwd)
    print(f"Hashed: {hashed}")
except Exception as e:
    print(f"ERROR: {e}")
