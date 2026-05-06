"""Authentication API routes."""
from datetime import timedelta

from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity,
)

from app.utils.validators import validate_signup, validate_login
from app.services.auth_service import (
    signup_admin,
    authenticate_admin,
    request_password_reset,
    reset_password,
)

auth_bp = Blueprint("auth", __name__, url_prefix="/api")


# ---------- SIGNUP ----------
@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json(silent=True) or {}

    ok, err = validate_signup(data)
    if not ok:
        return jsonify({"error": err}), 400

    try:
        admin = signup_admin(
            full_name=data["full_name"].strip(),
            email=data["email"].strip(),
            password=data["password"],
        )
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 409

    return jsonify({"message": "Account created successfully", "admin": admin.to_dict()}), 201


# ---------- LOGIN ----------
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    ok, err = validate_login(data)
    if not ok:
        return jsonify({"error": err}), 400

    remember_me = data.get("remember_me", False)

    try:
        admin = authenticate_admin(data["email"].strip(), data["password"])
    except ValueError:
        return jsonify({"error": "Invalid email or password"}), 401

    # Token lifetime depends on "remember me"
    expires = timedelta(days=30) if remember_me else timedelta(hours=1)
    token = create_access_token(
        identity=str(admin.id),
        expires_delta=expires,
        additional_claims={"email": admin.email, "full_name": admin.full_name},
    )

    return jsonify({
        "message": "Login successful",
        "access_token": token,
        "admin": admin.to_dict(),
    }), 200


# ---------- FORGOT PASSWORD ----------
@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip()

    if not email:
        return jsonify({"error": "Email is required"}), 400

    # Always returns the same success message
    request_password_reset(email)

    return jsonify({
        "message": "If an account with that email exists, a password reset link has been sent."
    }), 200


# ---------- RESET PASSWORD ----------
@auth_bp.route("/reset-password/<token>", methods=["POST"])
def reset_password_route(token):
    data = request.get_json(silent=True) or {}
    new_password = data.get("new_password", "")

    if len(new_password) < 8:
        return jsonify({"error": "Password must be at least 8 characters"}), 400

    try:
        reset_password(token, new_password)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify({"message": "Password has been reset successfully"}), 200


# ---------- CURRENT USER ----------
@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    from app.models.admin import Admin

    admin_id = get_jwt_identity()
    admin = Admin.query.get(int(admin_id))
    if not admin:
        return jsonify({"error": "Admin not found"}), 404
    return jsonify({"admin": admin.to_dict()}), 200
