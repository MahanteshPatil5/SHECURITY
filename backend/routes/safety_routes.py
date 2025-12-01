from flask import Blueprint, jsonify, request
from controllers.safety_controller import predict_safety

safety_blueprint = Blueprint("safety", __name__)

@safety_blueprint.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "ok", "message": "Safety API running"})

@safety_blueprint.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    latitude = data.get("latitude")
    longitude = data.get("longitude")
    time_hour = data.get("time_hour")

    result = predict_safety(latitude, longitude, time_hour)

    return jsonify(result)
