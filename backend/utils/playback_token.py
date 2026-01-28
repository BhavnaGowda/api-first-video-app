from itsdangerous import URLSafeTimedSerializer
from flask import current_app

def generate_playback_token(video_id):
    s = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])
    return s.dumps({"video_id": video_id})

def verify_playback_token(token, max_age=900):
    s = URLSafeTimedSerializer(current_app.config["SECRET_KEY"])
    return s.loads(token, max_age=max_age)
