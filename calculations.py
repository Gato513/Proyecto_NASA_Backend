# calculations.py (versión Render-friendly)
import math
import json
from shapely.geometry import shape, Point

# 🔹 Cargar polígonos de tierra desde GeoJSON
with open("data/ne_110m_land.json") as f:
    land_data = json.load(f)

land_polygons = [shape(feature["geometry"]) for feature in land_data["features"]]

# 🔹 Función para determinar si un punto está en océano
def impacto_en_oceano(lat, lon):
    punto = Point(lon, lat)
    return not any(punto.within(poly) for poly in land_polygons)

# 🔹 Función básica de cálculo de impacto
def calcular_impacto(diametro_km, velocidad_kms, densidad=3000):
    radio_m = (diametro_km * 1000) / 2
    volumen_m3 = (4/3) * math.pi * (radio_m ** 3)
    masa_kg = densidad * volumen_m3
    energia_J = 0.5 * masa_kg * (velocidad_kms * 1000) ** 2  

    magnitud_sismica = round(0.67 * (9.1 + 0.5 * (math.log10(energia_J) - 4)), 2)
    crater_km = round(diametro_km * 20, 2)

    return {
        "energia_J": energia_J,
        "magnitud_sismica": magnitud_sismica,
        "diametro_crater_km": crater_km
    }

# 🔹 Función avanzada con efectos según ubicación
def calcular_efectos(diametro_km, velocidad_kms, lat, lon, densidad=3000):
    base = calcular_impacto(diametro_km, velocidad_kms, densidad)
    energia_megatones = base["energia_J"] / 4.184e15  # convertir J → megatones TNT

    # Radios aproximados de efectos
    radio_onda_km = round((energia_megatones ** (1/3)) * 30, 2)
    radio_fuego_km = round(diametro_km * 40, 2)
    radio_tsunami_km = round(diametro_km * 120, 2) if impacto_en_oceano(lat, lon) else 0

    base.update({
        "energia_megatones": energia_megatones,
        "radio_onda_km": radio_onda_km,
        "radio_fuego_km": radio_fuego_km,
        "radio_tsunami_km": radio_tsunami_km,
    })
    return base
