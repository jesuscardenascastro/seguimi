from flask import Flask
from config import Config
from blueprints.auth import auth_bp
from blueprints.dashboard import dashboard_bp

app = Flask(__name__)
app.config.from_object(Config)

# Registrar blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)

@app.route('/')
def index():
    from flask import redirect, url_for
    return redirect(url_for('auth.login'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)