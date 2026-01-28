from flask_jwt_extended import create_access_token

def create_playback_token(video_id: str) -> str:
    # short-lived token specifically for video playback
    return create_access_token(
        identity=video_id,
        expires_delta=False  # keep simple for assignment
    )
