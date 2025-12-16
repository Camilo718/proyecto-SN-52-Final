from db import engine
from sqlalchemy import text

def seed_roles():
    with engine.connect() as connection:
        try:
            # Check if roles exist
            result = connection.execute(text("SELECT count(*) FROM roles"))
            count = result.scalar()
            
            if count == 0:
                print("Roles table is empty. Seeding roles...")
                connection.execute(text("INSERT INTO roles (id_rol, nombre, fecha_creacion) VALUES (1, 'Usuario', NOW()), (2, 'Admin', NOW())"))
                connection.commit()
                print("Roles seeded successfully.")
            else:
                print("Roles table already has data.")
        except Exception as e:
            print(f"Error seeding roles: {e}")

if __name__ == "__main__":
    seed_roles()
