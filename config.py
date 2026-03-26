import os

class Config:
    SECRET_KEY = 'tu_clave_secreta_aqui_cambiar_en_produccion'
    
    # MySQL Configuration
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = 'developer'
    MYSQL_DB = 'flask_login_db'
    
    @staticmethod
    def get_db_connection():
        import mysql.connector
        return mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB
        )