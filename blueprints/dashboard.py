from flask import Blueprint, render_template, session, redirect, url_for, flash
from functools import wraps

dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/dashboard')

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Por favor inicia sesión para acceder a esta página', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def permiso_required(permiso):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Por favor inicia sesión para acceder a esta página', 'error')
                return redirect(url_for('auth.login'))
            
            permisos = session.get('permisos', {})
            if not permisos.get(permiso, False):
                flash('No tienes permiso para acceder a esta página', 'error')
                return redirect(url_for('dashboard.index'))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@dashboard_bp.route('/')
@login_required
def index():
    return render_template('dashboard/index.html')

@dashboard_bp.route('/reporte1')
@login_required
@permiso_required('reporte1')
def reporte1():
    return render_template('reports/reporte1.html')

@dashboard_bp.route('/reporte2')
@login_required
@permiso_required('reporte2')
def reporte2():
    return render_template('reports/reporte2.html')

@dashboard_bp.route('/dashboard1')
@login_required
@permiso_required('dashboard1')
def dashboard1():
    return render_template('reports/dashboard1.html')

@dashboard_bp.route('/mapa1')
@login_required
@permiso_required('mapa1')
def mapa1():
    return render_template('reports/mapa1.html')

@dashboard_bp.route('/mapa2')
@login_required
@permiso_required('mapa2')
def mapa2():
    return render_template('reports/mapa2.html')