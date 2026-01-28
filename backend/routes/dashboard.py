from flask import Blueprint, jsonify, current_app
from flask_jwt_extended import jwt_required, create_access_token

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():
    videos = current_app.db.videos.find({"is_active": True}).limit(2)

    result = []
    for video in videos:
        playback_token = create_access_token(identity=str(video["_id"]))
        result.append({
            "id": str(video["_id"]),
            "title": video["title"],
            "description": video["description"],
            "thumbnail_url": video["thumbnail_url"],
            "playback_token": playback_token
        })

    return jsonify({"videos": result}), 200
