from flask import Flask
from flask_cors import CORS
from routes.safety_routes import safety_blueprint

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.register_blueprint(safety_blueprint, url_prefix="/api/v1/safety")

@app.route("/")
def home():
    return "SHEcurity.AI backend is running!"

if __name__ == '__main__':
    app.run(debug=True)
