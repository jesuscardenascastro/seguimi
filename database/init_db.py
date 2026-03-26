import mysql.connector
from werkzeug.security import generate_password_hash
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import Config

def init_database():
    # Primero conectamos sin base de datos para crearla
    conn = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD
    )
    cursor = conn.cursor()
    
    # Crear base de datos
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.MYSQL_DB}")
    cursor.close()
    conn.close()
    
    # Conectar a la base de datos específica
    conn = Config.get_db_connection()
    cursor = conn.cursor()
    
    # Crear tabla de usuarios
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombres VARCHAR(100) NOT NULL,
            apellidos VARCHAR(100) NOT NULL,
            dni VARCHAR(20) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            clave_hash VARCHAR(255) NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Crear tabla de permisos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS permisos (
            id INT AUTO_INCREMENT PRIMARY KEY,
            usuario_id INT NOT NULL,
            puede_ver_reporte1 BOOLEAN DEFAULT FALSE,
            puede_ver_reporte2 BOOLEAN DEFAULT FALSE,
            puede_ver_dashboard1 BOOLEAN DEFAULT FALSE,
            puede_ver_mapa1 BOOLEAN DEFAULT FALSE,
            puede_ver_mapa2 BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
            UNIQUE KEY unique_usuario (usuario_id)
        )
    """)
    
    # Insertar algunos usuarios de ejemplo
    usuarios_ejemplo = [
        ('Admin', 'Sistema', '12345678', 'admin@example.com', generate_password_hash('admin123'), 
         True, True, True, True, True),
        ('Usuario', 'Normal', '87654321', 'user@example.com', generate_password_hash('user123'),
         True, False, True, False, False),
        ('Reportes', 'Only', '11223344', 'reports@example.com', generate_password_hash('reports123'),
         True, True, False, False, False)
    ]
    
    for usuario in usuarios_ejemplo:
        nombres, apellidos, dni, email, clave_hash, r1, r2, d1, m1, m2 = usuario
        
        # Insertar usuario
        cursor.execute("""
            INSERT IGNORE INTO usuarios (nombres, apellidos, dni, email, clave_hash)
            VALUES (%s, %s, %s, %s, %s)
        """, (nombres, apellidos, dni, email, clave_hash))
        
        # Obtener el ID del usuario insertado
        cursor.execute("SELECT id FROM usuarios WHERE dni = %s", (dni,))
        usuario_id = cursor.fetchone()[0]
        
        # Insertar permisos
        cursor.execute("""
            INSERT IGNORE INTO permisos 
            (usuario_id, puede_ver_reporte1, puede_ver_reporte2, puede_ver_dashboard1, puede_ver_mapa1, puede_ver_mapa2)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (usuario_id, r1, r2, d1, m1, m2))
    
    conn.commit()
    cursor.close()
    conn.close()
    print("Base de datos inicializada correctamente")

if __name__ == "__main__":
    init_database()