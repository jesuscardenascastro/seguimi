from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from config import Config
import mysql.connector

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        dni = request.form['dni']
        clave = request.form['clave']
        
        try:
            conn = Config.get_db_connection()
            cursor = conn.cursor(dictionary=True)
            
            # Buscar usuario por DNI
            cursor.execute("""
                SELECT u.*, p.* 
                FROM usuarios u 
                LEFT JOIN permisos p ON u.id = p.usuario_id 
                WHERE u.dni = %s
            """, (dni,))
            
            usuario = cursor.fetchone()
            cursor.close()
            conn.close()
            
            if usuario and check_password_hash(usuario['clave_hash'], clave):
                # Guardar información en sesión
                session['user_id'] = usuario['id']
                session['user_name'] = f"{usuario['nombres']} {usuario['apellidos']}"
                session['user_dni'] = usuario['dni']
                
                # Guardar permisos en sesión
                session['permisos'] = {
                    'reporte1': usuario['puede_ver_reporte1'] == 1,
                    'reporte2': usuario['puede_ver_reporte2'] == 1,
                    'dashboard1': usuario['puede_ver_dashboard1'] == 1,
                    'mapa1': usuario['puede_ver_mapa1'] == 1,
                    'mapa2': usuario['puede_ver_mapa2'] == 1
                }
                
                flash('Inicio de sesión exitoso', 'success')
                return redirect(url_for('dashboard.index'))
            else:
                flash('DNI o contraseña incorrectos', 'error')
                
        except mysql.connector.Error as e:
            flash(f'Error de base de datos: {str(e)}', 'error')
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada correctamente', 'success')
    return redirect(url_for('auth.login'))