# nasa_api.py
import requests
import os

NASA_API_KEY = "NAxfAoQtiUGpszEqkk99HHMe3I6KRfivY2fITQeb"
BASE_URL = "https://api.nasa.gov/neo/rest/v1/neo/"

def get_asteroid_data(asteroid_id="3542519"):
    """
    Obtiene datos de un asteroide específico por ID desde la API de la NASA NEO.
    Ejemplo de ID válido: 3542519 (Apophis)
    """
    url = f"{BASE_URL}{asteroid_id}?api_key={NASA_API_KEY}"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Error al obtener datos del asteroide: {response.status_code}")

    data = response.json()

    # Extraemos los datos relevantes
    nombre = data.get("name")
    estimated_diameter = data["estimated_diameter"]["kilometers"]
    diametro = (estimated_diameter["estimated_diameter_min"] + estimated_diameter["estimated_diameter_max"]) / 2

    # Tomamos la velocidad de la aproximación más reciente
    acercamientos = data["close_approach_data"]
    velocidad_kms = float(acercamientos[0]["relative_velocity"]["kilometers_per_second"])

    return {
        "nombre": nombre,
        "diametro_km": diametro,
        "velocidad_kms": velocidad_kms
    }

def get_near_earth_asteroids(limit=10):
    """
    Obtiene una lista de asteroides cercanos a la Tierra para llenar el menú desplegable.
    Devuelve lista de dicts: {id, nombre}
    """
    url = f"https://api.nasa.gov/neo/rest/v1/neo/browse?api_key={NASA_API_KEY}"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Error al obtener asteroides: {response.status_code}")

    data = response.json()
    neos = data.get("near_earth_objects", [])

    asteroids_list = []
    for neo in neos[:limit]:
        asteroids_list.append({
            "id": neo["id"],
            "nombre": neo["name"]
        })
    
    return asteroids_list


if __name__ == "__main__":
    print(get_asteroid_data())
    print(get_near_earth_asteroids())

