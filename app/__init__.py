from __future__ import annotations
import os
from flask import Flask, send_from_directory
from .config import Config
from .extensions import db, migrate, login_manager, csrf


def create_app(test_config: dict | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    # Load default config
    app.config.from_object(Config)

    # Override with test config if provided
    if test_config:
        app.config.update(test_config)

    # Ensure instance and upload folders exist
    os.makedirs(app.instance_path, exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    # Init extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    # Import models to register with SQLAlchemy
    from . import models  # noqa: F401

    # Blueprints (registered later when implemented)
    from .auth.routes import bp as auth_bp  # type: ignore
    from .admin.routes import bp as admin_bp  # type: ignore
    from .person.routes import bp as person_bp  # type: ignore
    from .events.routes import bp as events_bp  # type: ignore

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(person_bp, url_prefix="/personas")
    app.register_blueprint(events_bp, url_prefix="/eventos")

    # Simple index route
    @app.get("/")
    def index():
        from flask import redirect, url_for
        return redirect(url_for("person.index"))

    # CLI commands placeholder (will be populated later)
    register_cli_commands(app)

    # Serve uploaded media
    @app.get("/media/<path:filename>")
    def media(filename: str):
        return send_from_directory(app.config["UPLOAD_FOLDER"], filename, as_attachment=False)

    return app


def register_cli_commands(app: Flask) -> None:
    from werkzeug.security import generate_password_hash
    from .models import User

    @app.cli.command("say-hello")
    def say_hello():  # pragma: no cover
        print("Hola, mundo!")

    @app.cli.command("create-admin")
    def create_admin():  # pragma: no cover
        """Create an initial admin user using env vars ADMIN_USER, ADMIN_PASS, ADMIN_EMAIL"""
        import os
        username = os.environ.get("ADMIN_USER", "admin")
        password = os.environ.get("ADMIN_PASS", "admin1234")
        email = os.environ.get("ADMIN_EMAIL")
        from flask import current_app
        with app.app_context():
            existing = User.query.filter_by(username=username).first()
            if existing:
                print(f"Usuario {username} ya existe")
                return
            user = User(
                username=username,
                email=email,
                password_hash=generate_password_hash(password),
                is_admin=True,
            )
            db.session.add(user)
            db.session.commit()
            print(f"Usuario admin creado: {username}")
