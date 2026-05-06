"""
Flask application factory.
"""
import os
from flask import Flask
from config import config_by_name
from app.extensions import db, bcrypt, jwt, migrate


def create_app(config_name: str = "default") -> Flask:
    app = Flask(
        __name__,
        static_folder=os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "sky"),
        static_url_path="/static",
    )
    app.config.from_object(config_by_name.get(config_name, config_by_name["default"]))

    # Ensure instance folder exists
    os.makedirs(os.path.join(os.path.dirname(os.path.dirname(__file__)), "instance"), exist_ok=True)

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    # Import models so tables are known to SQLAlchemy
    from app.models import admin, opportunity  # noqa: F401

    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.opportunities import opportunities_bp
    from app.routes.pages import pages_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(opportunities_bp)
    app.register_blueprint(pages_bp)

    # Create tables
    with app.app_context():
        db.create_all()

    return app
