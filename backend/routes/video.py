from flask import Blueprint, jsonify, request, current_app
from bson import ObjectId
from utils.playback_token import verify_playback_token


video_bp = Blueprint("video", __name__)

@video_bp.route("/video/<video_id>/stream", methods=["GET"])
def stream_video(video_id):
    token = request.args.get("token")
    if not token:
        return jsonify({"error": "Playback token missing"}), 401

    try:
        data = verify_playback_token(token)
    except Exception:
        return jsonify({"error": "Invalid or expired token"}), 401

    if data["video_id"] != video_id:
        return jsonify({"error": "Token mismatch"}), 403

    video = current_app.db.videos.find_one(
        {"_id": ObjectId(video_id), "is_active": True}
    )

    if not video:
        return jsonify({"error": "Video not found"}), 404

    # YouTube hidden behind backend
    embed_url = f"https://www.youtube.com/embed/{video['youtube_id']}"

    return jsonify({
        "embed_url": embed_url
    }), 200
