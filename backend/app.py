from flask import Flask
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from pymongo import MongoClient

from config import Config
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.video import video_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ✅ THIS IS THE FIX
    CORS(
        app,
        resources={r"/*": {"origins": "*"}},
        supports_credentials=True
    )

    JWTManager(app)

    mongo_client = MongoClient(app.config["MONGO_URI"])
    app.db = mongo_client["video_app"]

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(video_bp)

    return app

app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
