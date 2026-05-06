"""Page-serving routes — serves the frontend HTML."""
import os
from flask import Blueprint, send_from_directory

pages_bp = Blueprint("pages", __name__)

FRONTEND_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "frontend", "sky",
)


@pages_bp.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "admin.html")


@pages_bp.route("/<path:filename>")
def serve_static(filename):
    return send_from_directory(FRONTEND_DIR, filename)
