from db import engine
from sqlalchemy import text

def update_roles():
    with engine.connect() as connection:
        try:
            print("Cleaning existing roles...")
            # Desactivar chequeo de claves foráneas temporalmente para poder truncar/borrar
            connection.execute(text("SET FOREIGN_KEY_CHECKS = 0"))
            connection.execute(text("TRUNCATE TABLE roles"))
            connection.execute(text("SET FOREIGN_KEY_CHECKS = 1"))
            
            print("Inserting new roles...")
            sql = """
            INSERT INTO `roles` (`id_rol`, `fecha_creacion`, `nombre`) VALUES
                (1, '2025-11-06', 'lector'),
                (2, '2025-11-06', 'escritor'),
                (3, '2025-11-06', 'editor'),
                (4, '2025-11-06', 'admin');
            """
            connection.execute(text(sql))
            connection.commit()
            print("✅ Roles updated successfully!")
            
            # Verify
            result = connection.execute(text("SELECT * FROM roles"))
            print("\nCurrent Roles:")
            for row in result:
                print(row)
                
        except Exception as e:
            print(f"❌ Error updating roles: {e}")

if __name__ == "__main__":
    update_roles()
