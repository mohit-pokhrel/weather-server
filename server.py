from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

@app.route("/weather", methods=["POST"])
def weather():
    data = request.get_json()

    lat = data.get("lat")
    lon = data.get("lon")

    print(f"Received coordinates: {lat}, {lon}")

    # Fetch real weather from Open-Meteo (completely free, no API key needed)
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current_weather=true"
        f"&hourly=temperature_2m,relativehumidity_2m,windspeed_10m"
    )

    response = requests.get(url)
    weather_data = response.json()

    current = weather_data.get("current_weather", {})

    return jsonify({
        "status": "success",
        "temperature": current.get("temperature"),
        "windspeed": current.get("windspeed"),
        "weathercode": current.get("weathercode"),
        "lat": lat,
        "lon": lon
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)