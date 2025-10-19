from __future__ import annotations
from datetime import datetime, date
from typing import Optional
from sqlalchemy import func
from flask_login import UserMixin
from .extensions import db, login_manager


class TimestampMixin:
    created_at = db.Column(db.DateTime, nullable=False, server_default=func.now())
    updated_at = db.Column(
        db.DateTime, nullable=False, server_default=func.now(), onupdate=func.now()
    )


class User(UserMixin, TimestampMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=True, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, nullable=False, default=False)

    def __repr__(self) -> str:  # pragma: no cover
        return f"<User {self.username} admin={self.is_admin}>"

    @property
    def display_name(self) -> str:
        return self.username


@login_manager.user_loader
def load_user(user_id: str) -> Optional["User"]:
    try:
        return User.query.get(int(user_id))
    except Exception:
        return None


class Person(TimestampMixin, db.Model):
    __tablename__ = "persons"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    national_id = db.Column(db.String(50), nullable=False, unique=True, index=True)  # cédula
    phone = db.Column(db.String(50), nullable=True)

    height_cm = db.Column(db.Float, nullable=True)  # estatura
    weight_kg = db.Column(db.Float, nullable=True)  # peso
    blood_type = db.Column(db.String(10), nullable=True)
    allergies = db.Column(db.Text, nullable=True)
    medical_condition = db.Column(db.Text, nullable=True)

    guardian_full_name = db.Column(db.String(200), nullable=True)
    guardian_phone = db.Column(db.String(50), nullable=True)

    join_date = db.Column(db.Date, nullable=True)  # Día en que ingresó a los scouts
    progress = db.Column(db.Text, nullable=True)  # Adelanto

    events = db.relationship(
        "Event",
        back_populates="person",
        cascade="all, delete-orphan",
        order_by="Event.date.desc()",
    )

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Person {self.full_name} ({self.national_id})>"


class Event(TimestampMixin, db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)
    person_id = db.Column(db.Integer, db.ForeignKey("persons.id", ondelete="CASCADE"), nullable=False, index=True)
    date = db.Column(db.Date, nullable=False, index=True)
    category = db.Column(db.String(50), nullable=False)  # campamento, salida, insignia, otro
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)

    person = db.relationship("Person", back_populates="events")
    media_files = db.relationship(
        "Media",
        back_populates="event",
        cascade="all, delete-orphan",
        order_by="Media.uploaded_at.desc()",
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Event {self.category} {self.title} on {self.date}>"


class Media(TimestampMixin, db.Model):
    __tablename__ = "media"

    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(
        db.Integer, db.ForeignKey("events.id", ondelete="CASCADE"), nullable=False, index=True
    )
    file_path = db.Column(db.String(500), nullable=False)  # relative to UPLOAD_FOLDER
    original_filename = db.Column(db.String(255), nullable=False)
    media_type = db.Column(db.String(10), nullable=False)  # image or video
    file_size = db.Column(db.Integer, nullable=True)

    event = db.relationship("Event", back_populates="media_files")

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Media {self.media_type} {self.original_filename}>"
