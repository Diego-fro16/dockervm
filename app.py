from flask import Flask, render_template
import platform, getpass, os

app = Flask(__name__)

def obtener_info():
    return [
        {"clave": "Sistema operativo", "valor": platform.system()},
        {"clave": "Versión del OS", "valor": platform.version()},
        {"clave": "Arquitectura", "valor": platform.machine()},
        {"clave": "Usuario actual", "valor": getpass.getuser()},
        {"clave": "Directorio actual", "valor": os.getcwd()}
    ]

@app.route('/')
def index():
    return render_template('index.html', info=obtener_info())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
