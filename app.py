# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
from nasa_api import get_asteroid_data, get_near_earth_asteroids
from calculations import calcular_efectos, impacto_en_oceano

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "mensaje": "🚀 API Locura por los Meteoritos",
        "endpoints": ["/impacto?asteroid_id=3542519&lat=0&lon=0"]
    })

@app.route("/impacto")
def impacto():
    """
    Devuelve datos del asteroide + efectos del impacto
    incluyendo:
    - energías
    - radios de onda, fuego y tsunami
    - si cae en tierra o mar
    """
    asteroid_id = request.args.get("asteroid_id", "3542519")  # default: Apophis
    lat = float(request.args.get("lat", "0"))
    lon = float(request.args.get("lon", "0"))

    try:
        datos = get_asteroid_data(asteroid_id)
        impacto = calcular_efectos(datos["diametro_km"], datos["velocidad_kms"], lat, lon)

        return jsonify({
            "nombre": datos["nombre"],
            "diametro_km": datos["diametro_km"],
            "velocidad_kms": datos["velocidad_kms"],
            "lat": lat,
            "lon": lon,
            "impacto_en_oceano": impacto_en_oceano(lat, lon),
            **impacto
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/asteroides")
def asteroides():
    """Devuelve lista de asteroides cercanos"""
    try:
        lista = get_near_earth_asteroids(limit=10)
        return jsonify(lista)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))  # Render asigna PORT
    app.run(host="0.0.0.0", port=port, debug=True)
