# API-First Video App

An API-first React Native application backed by a Flask + MongoDB backend.
The mobile app acts as a thin client and depends entirely on backend APIs for all business logic.

---

## 🎯 Goal

Build a React Native app that depends entirely on a Flask backend.
The frontend contains **no business logic**.

---

## 🏗 Architecture (Non-Negotiable)

React Native App → Flask API → MongoDB  
                             ↓  
                        YouTube (abstracted)

❗ The frontend never directly uses YouTube URLs.

---

## 📱 Mobile App (React Native)

The app only:
- Calls APIs
- Stores JWT
- Renders data
- Sends user actions

No filtering or logic exists in the frontend.

### Screens
- Signup
- Login
- Dashboard
- Video Player
- Settings (Logout)

---

## 🔐 Authentication (JWT)

### Endpoints
| Method | Endpoint | Purpose |
|------|---------|--------|
| POST | /auth/signup | Register user |
| POST | /auth/login | Login |
| GET | /auth/me | Get user profile |
| POST | /auth/logout | Logout |

Passwords are securely hashed.

---

## 🎥 Video System (Option B – Secure)

The backend never sends raw YouTube URLs.

### Dashboard Response
```json
{
  "id": "video_id",
  "title": "How Startups Fail",
  "description": "Lessons from real founders",
  "thumbnail_url": "...",
  "playback_token": "signed_token"
}
```

### Playback Flow
1. App requests:
```
/video/<id>/stream?token=<playback_token>
```
2. Backend verifies token
3. Backend returns embed-safe stream

This hides the YouTube source completely.

---

## 🗃 Database Models

### User
```json
{
  "id": "...",
  "name": "...",
  "email": "...",
  "password_hash": "...",
  "created_at": "..."
}
```

### Video
```json
{
  "id": "...",
  "title": "...",
  "description": "...",
  "youtube_id": "...",
  "thumbnail_url": "...",
  "is_active": true
}
```

---

## 🛠 Tech Stack

Frontend:
- React Native
- Expo Router
- Axios
- AsyncStorage

Backend:
- Flask
- Flask-JWT-Extended
- MongoDB (PyMongo)
- bcrypt

---

## ⚙️ Setup Instructions

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Runs on:
```
http://127.0.0.1:5000
```

### Frontend
```bash
cd frontend
npm install
npx expo start
```

---

## ⚠️ Known Limitation

On physical mobile devices (Expo Go), API calls may fail due to:
- Local network restrictions
- Firewall / hotspot routing

Backend APIs work correctly via browser and Postman.
The architecture and security design remain correct.

---

## 🤖 AI Usage

AI was used for:
- Boilerplate generation
- Debugging guidance
- Architecture validation

All logic and structure were manually reviewed and fixed where needed.

---

## 🎥 Demo Video (Loom)

The Loom video explains:
- Architecture decisions
- JWT authentication flow
- Video abstraction strategy
- Challenges faced and fixes applied
