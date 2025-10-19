from __future__ import annotations
from flask import render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required
from . import bp
from ..auth.utils import admin_required
from ..extensions import db
from ..models import Event, Person, Media
from ..forms import EventForm, MediaUploadForm
from werkzeug.utils import secure_filename
import os


@bp.get("/")
@login_required
def index():
    person_id = request.args.get("person_id", type=int)
    events = Event.query
    if person_id:
        events = events.filter_by(person_id=person_id)
    events = events.order_by(Event.date.desc()).all()
    people = Person.query.order_by(Person.last_name.asc()).all()
    return render_template("events/index.html", events=events, people=people, person_id=person_id)


@bp.route("/crear/<int:person_id>", methods=["GET", "POST"])
@login_required
@admin_required
def create_event(person_id: int):
    person = Person.query.get_or_404(person_id)
    form = EventForm()
    if form.validate_on_submit():
        event = Event(
            person_id=person.id,
            category=form.category.data,
            title=form.title.data,
            date=form.date.data,
            description=form.description.data,
        )
        db.session.add(event)
        db.session.commit()
        flash("Evento creado", "success")
        return redirect(url_for("person.resume", person_id=person.id))
    return render_template("events/form.html", form=form, person=person)


@bp.route("/<int:event_id>/subir", methods=["GET", "POST"])
@login_required
@admin_required
def upload_media(event_id: int):
    event = Event.query.get_or_404(event_id)
    form = MediaUploadForm()
    if form.validate_on_submit():
        for storage in form.files.data:
            filename = secure_filename(storage.filename)
            if not filename:
                continue
            # Determine type by extension
            ext = filename.rsplit('.', 1)[-1].lower()
            media_type = 'image' if ext in current_app.config['ALLOWED_IMAGE_EXTENSIONS'] else 'video'
            # Save file under uploads/person_{id}/event_{id}/
            folder = os.path.join(current_app.config['UPLOAD_FOLDER'], f"person_{event.person_id}", f"event_{event.id}")
            os.makedirs(folder, exist_ok=True)
            abs_path = os.path.join(folder, filename)
            storage.save(abs_path)
            rel_path = os.path.relpath(abs_path, current_app.config['UPLOAD_FOLDER'])
            media = Media(
                event_id=event.id,
                file_path=rel_path,
                original_filename=filename,
                media_type=media_type,
                file_size=os.path.getsize(abs_path),
            )
            db.session.add(media)
        db.session.commit()
        flash("Archivos subidos", "success")
        return redirect(url_for("person.resume", person_id=event.person_id))
    return render_template("events/upload.html", form=form, event=event)
