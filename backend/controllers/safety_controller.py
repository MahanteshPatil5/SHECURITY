# SHEcurity.AI/backend/controllers/safety_controller.py

from flask import jsonify
from geopy.distance import geodesic

def predict_safety(latitude, longitude, time_hour):
    """
    Main function used by the safety_routes blueprint.
    Takes:
        latitude (float)
        longitude (float)
        time_hour (int)
    Returns:
        dictionary with risk_level, safe_routes, safety_tip
    """

    # Basic validation
    if latitude is None or longitude is None or time_hour is None:
        return {
            "error": "Missing required fields.",
            "required_fields": ["latitude", "longitude", "time_hour"]
        }

    if not (0 <= int(time_hour) <= 23):
        return {
            "error": "time_hour must be between 0 and 23."
        }

    # --- FAKE AI Prediction Logic ---
    hour = int(time_hour)

    if hour >= 22 or hour <= 5:
        risk_level = "HIGH"
        safety_tip = "Late hour. Use a well-lit route and share live location."
    elif 18 <= hour < 22:
        risk_level = "MEDIUM"
        safety_tip = "Evening commute. Stay alert."
    else:
        risk_level = "LOW"
        safety_tip = "Daytime. Normal precautions apply."

    # --- Safe Route Simulation ---
    # approx 0.0045 degrees = 500m north
    safe_route_lat = float(latitude) + 0.0045
    safe_route_lng = float(longitude)

    safe_routes = [
        {
            "name": "Recommended Safer Route",
            "start": [latitude, longitude],
            "end": [safe_route_lat, safe_route_lng],
            "distance": "0.5 km",
            "reason": "Bypasses potentially risky areas (simulated)"
        }
    ]

    return {
        "risk_level": risk_level,
        "safe_routes": safe_routes,
        "safety_tip": safety_tip,
        "prediction_confidence": "75%"
    }
