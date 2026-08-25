import psycopg2
from psycopg2 import Extras

# Configuración de la conexión a la base de datos PostgreSQL
DB_CONFIG = {
    "dbname": "gestion_db",
    "user": "postgres",
    "password": "tu_password",
    "host": "localhost",
    "port": "5432"
}

def conectar_db():
    """Establece conexión con la base de datos PostgreSQL."""
    try:
        conexion = psycopg2.connect(**DB_CONFIG)
        print(" Conexión exitosa a PostgreSQL.")
        return conexion
    except Exception as e:
        print(f" Error al conectar a la base de datos: {e}")
        return None

def crear_tabla_usuarios(conexion):
    """Crea una tabla básica de usuarios si no existe."""
    query = """
    CREATE TABLE IF NOT EXISTS usuarios (
        id SERIAL PRIMARY KEY,
        nombre VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    try:
        with conexion.cursor() as cursor:
            cursor.execute(query)
            conexion.commit()
            print(" Tabla 'usuarios' verificada/creada correctamente.")
    except Exception as e:
        print(f" Error al crear la tabla: {e}")

def insertar_usuario(conexion, nombre, email):
    """Inserta un nuevo registro utilizando consultas preparadas."""
    query = "INSERT INTO usuarios (nombre, email) VALUES (%s, %s) RETURNING id;"
    try:
        with conexion.cursor() as cursor:
            cursor.execute(query, (nombre, email))
            nuevo_id = cursor.fetchone()[0]
            conexion.commit()
            print(f"👤 Usuario '{nombre}' insertado con exito (ID: {nuevo_id}).")
    except Exception as e:
        conexion.rollback()
        print(f" Error al insertar usuario: {e}")

def obtener_usuarios(conexion):
    """Consulta y muestra todos los usuarios almacenados."""
    query = "SELECT id, nombre, email, fecha_registro FROM usuarios ORDER BY id ASC;"
    try:
        with conexion.cursor(cursor_factory=Extras.RealDictCursor) as cursor:
            cursor.execute(query)
            resultados = cursor.fetchall()
            print("\n--- LISTA DE USUARIOS ---")
            for usuario in resultados:
                print(f"ID: {usuario['id']} | Nombre: {usuario['nombre']} | Email: {usuario['email']}")
    except Exception as e:
        print(f" Error al consultar usuarios: {e}")

if __name__ == "__main__":
    # Flujo principal de prueba
    conn = conectar_db()
    if conn:
        crear_tabla_usuarios(conn)
        # Ejemplo de inserción
        insertar_usuario(conn, "Junior Dev", "developer@ejemplo.com")
        # Ejemplo de lectura
        obtener_usuarios(conn)
        # Cierre de conexión
        conn.close()
        print(" Conexión cerrada correctamente.")
