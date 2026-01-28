from backend.app import app

with app.app_context():
    app.db.videos.delete_many({})  # clear old data

    app.db.videos.insert_many([
        {
            "title": "How Startups Fail",
            "description": "Lessons from real founders",
            "youtube_id": "bNpx7gpSqbY",
            "thumbnail_url": "https://img.youtube.com/vi/bNpx7gpSqbY/hqdefault.jpg",
            "is_active": True
        },
        {
            "title": "Building Products Users Love",
            "description": "Product thinking explained",
            "youtube_id": "E7wJTI-1dvQ",
            "thumbnail_url": "https://img.youtube.com/vi/E7wJTI-1dvQ/hqdefault.jpg",
            "is_active": True
        }
    ])

print("✅ Videos seeded successfully")
