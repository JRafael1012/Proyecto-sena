from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import os

app = Flask(__name__,
    static_folder='../frontend',
    template_folder='../frontend'
)
app.secret_key = os.environ.get('SECRET_KEY', 'clave-segura-cambiar-en-produccion')
CORS(app)

# ========================================
# Rutas - Sirven las páginas del frontend
# ========================================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/registro')
def registro():
    return render_template('registro.html')

@app.route('/panel')
def panel():
    return render_template('panel.html')

@app.route('/lista')
def lista():
    return render_template('lista.html')

@app.route('/agendamiento')
def agendamiento():
    return render_template('agendamiento.html')

@app.route('/notificacion')
def notificacion():
    return render_template('notificacion.html')

@app.route('/contacto')
def contacto():
    return render_template('contacto.html')

@app.route('/soporte')
def soporte():
    return render_template('soporte.html')

@app.route('/servicios')
def servicios():
    return render_template('servicios.html')

# ========================================
# API - Endpoints para el frontend
# ========================================

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    # TODO: validar contra base de datos
    return jsonify({'mensaje': 'Login endpoint - pendiente de implementar'}), 200

@app.route('/api/registro', methods=['POST'])
def api_registro():
    data = request.get_json()
    # TODO: guardar en base de datos
    return jsonify({'mensaje': 'Registro endpoint - pendiente de implementar'}), 201

@app.route('/api/movimientos', methods=['GET', 'POST'])
def api_movimientos():
    if request.method == 'GET':
        # TODO: obtener movimientos del usuario
        return jsonify({'movimientos': []}), 200
    elif request.method == 'POST':
        data = request.get_json()
        # TODO: guardar movimiento
        return jsonify({'mensaje': 'Movimiento guardado'}), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)
