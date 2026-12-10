import os
import json
import urllib.request
from flask import Flask, jsonify

app = Flask(__name__)

# URL del microservicio ms-chao
CHAO_URL = os.getenv("CHAO_URL")

# Endpoints disponibles
endpoints = {
    "GET /hola": "Mensaje de saludo",
    "GET /live": "Estado de salud del servicio"
}

# Raiz del microservicio
@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "endpoints-disponibles": endpoints,
        "service": "ms-hola",
        "message": "Bienvenido al microservicio ms-hola"
    })

# Endpoint principal
@app.route("/hola", methods=["GET"])
def hola():
    try:
        with urllib.request.urlopen(
            f"{CHAO_URL}/chao", timeout=5
        ) as response:
            data = json.loads(response.read())

        return jsonify({
            "message": f"hola -> {data['message']}"
        })

    except Exception:
        return jsonify({
            "error": "No se pudo conectar con ms-chao"
        }), 503

# Estado de salud del servicio
@app.route("/live", methods=["GET"])
def live():
    return jsonify({"status": "ok"})

# Manejar rutas no encontradas
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Not Found",
        "message": "El endpoint solicitado no existe",
        "endpoints": endpoints
    }), 404

# Iniciar la aplicación
if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)