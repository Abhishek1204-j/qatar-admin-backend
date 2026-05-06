"""Auth service — business logic for signup, login, forgot-password."""
import secrets
from datetime import datetime, timezone, timedelta

from flask import current_app

from app.extensions import db
from app.models.admin import Admin


def signup_admin(full_name: str, email: str, password: str) -> Admin:
    """Create a new admin account. Raises ValueError on duplicate email."""
    existing = Admin.query.filter_by(email=email.lower()).first()
    if existing:
        raise ValueError("An account with this email already exists")

    admin = Admin(full_name=full_name, email=email.lower())
    admin.set_password(password)
    db.session.add(admin)
    db.session.commit()
    return admin


def authenticate_admin(email: str, password: str) -> Admin:
    """Verify credentials. Raises ValueError on mismatch."""
    admin = Admin.query.filter_by(email=email.lower()).first()
    if not admin or not admin.check_password(password):
        raise ValueError("Invalid email or password")
    return admin


def request_password_reset(email: str) -> str | None:
    """
    Generate a reset token if the email exists.
    Always returns None to the caller — the route returns a generic
    success message regardless.
    """
    admin = Admin.query.filter_by(email=email.lower()).first()
    if not admin:
        return None

    token = secrets.token_urlsafe(48)
    expiry_seconds = current_app.config.get("PASSWORD_RESET_EXPIRY_SECONDS", 3600)
    admin.reset_token = token
    admin.reset_token_expires = datetime.now(timezone.utc) + timedelta(seconds=expiry_seconds)
    db.session.commit()

    # Log the reset link (no email sending)
    current_app.logger.info(
        "Password reset token generated for %s: %s (expires %s)",
        email, token, admin.reset_token_expires.isoformat(),
    )
    return token


def reset_password(token: str, new_password: str) -> None:
    """Reset password using a valid token. Raises ValueError on invalid/expired token."""
    admin = Admin.query.filter_by(reset_token=token).first()
    if not admin:
        raise ValueError("Invalid or expired reset link")

    if admin.reset_token_expires is None or admin.reset_token_expires.replace(
        tzinfo=timezone.utc
    ) < datetime.now(timezone.utc):
        raise ValueError("Reset link has expired. Please request a new one.")

    admin.set_password(new_password)
    admin.reset_token = None
    admin.reset_token_expires = None
    db.session.commit()
