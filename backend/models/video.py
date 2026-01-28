from flask import Blueprint, jsonify, request, current_app
from flask_jwt_extended import jwt_required
from bson import ObjectId
from utils.playback import generate_playback_token


video_bp = Blueprint("video", __name__)

@video_bp.route("/video/<video_id>/refresh-token", methods=["POST"])
@jwt_required()
def refresh_playback_token(video_id):
    video = current_app.db.videos.find_one(
        {"_id": ObjectId(video_id), "is_active": True}
    )

    if not video:
        return jsonify({"error": "Video not found"}), 404

    new_token = generate_playback_token(video_id)

    return jsonify({
        "playback_token": new_token
    }), 200
