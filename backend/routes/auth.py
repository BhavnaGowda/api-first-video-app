from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)
from models.user import User
from utils.security import hash_password, check_password



from bson.objectid import ObjectId

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


# =========================
# SIGNUP
# =========================
@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    users = current_app.db.users

    # Check if user already exists
    if users.find_one({"email": email}):
        return jsonify({"error": "Email already registered"}), 409

    password_hash = hash_password(password)
    user = User(name, email, password_hash)

    users.insert_one(user.__dict__)

    return jsonify({"message": "User registered successfully"}), 201


# =========================
# LOGIN
# =========================
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password required"}), 400

    users = current_app.db.users
    user = users.find_one({"email": email})

    if not user or not check_password(password, user["password_hash"]):
        return jsonify({"error": "Invalid email or password"}), 401

    access_token = create_access_token(identity=str(user["_id"]))

    return jsonify({"access_token": access_token}), 200


# =========================
# GET CURRENT USER
# =========================
@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = get_jwt_identity()

    users = current_app.db.users
    user = users.find_one(
        {"_id": ObjectId(user_id)},
        {"password_hash": 0}
    )

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "name": user["name"],
        "email": user["email"]
    }), 200


# =========================
# LOGOUT (MOCK / OPTIONAL)
# =========================
@auth_bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    # JWT invalidation can be implemented with token blacklist
    return jsonify({"message": "Logged out successfully"}), 200
