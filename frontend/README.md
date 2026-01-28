# API-First Video App

## Overview
This project demonstrates an API-first architecture where a React Native app acts as a thin client and all business logic resides in a Flask backend.

Architecture:
React Native → Flask API → MongoDB  
YouTube is abstracted behind backend logic.

---

## Features
- JWT Authentication
- Secure video access (YouTube URLs hidden)
- Backend-driven dashboard
- Clean separation of concerns

---

## Setup Instructions

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

Runs on:
http://localhost:5000


Frontend
cd frontend
npm install
npx expo start


Known Limitation

When running on Expo Go (Android), HTTP requests to a local Flask server may cause Axios Network Error.

This is a known Expo Go + Android limitation related to:

Cleartext HTTP restrictions

LAN IP access

Development environment security policies

Backend APIs are fully functional and verified via browser/Postman.

In production, this would be resolved using HTTPS or cloud deployment.