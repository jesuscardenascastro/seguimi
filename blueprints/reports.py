from flask import Blueprint
from .dashboard import login_required, permiso_required

reports_bp = Blueprint('reports', __name__, url_prefix='/reports')

# Puedes mover algunas rutas aquí si quieres más organización