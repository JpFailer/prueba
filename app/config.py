from __future__ import annotations
import os
from pathlib import Path


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-change-me")

    # Database
    instance_dir = os.environ.get("FLASK_INSTANCE_PATH") or os.path.join(
        os.getcwd(), "instance"
    )
    db_path = os.environ.get("DATABASE_PATH") or os.path.join(instance_dir, "app.db")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{db_path}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Uploads
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER") or os.path.join(
        os.getcwd(), "uploads"
    )
    MAX_CONTENT_LENGTH = 256 * 1024 * 1024  # 256MB
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}
    ALLOWED_VIDEO_EXTENSIONS = {"mp4", "mov", "avi", "webm"}

    # Security
    SESSION_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Internationalization defaults
    DEFAULT_LOCALE = "es"
