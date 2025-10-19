from __future__ import annotations
from flask import render_template, request, redirect, url_for, flash
from . import bp
from ..extensions import db
from ..models import Person
from ..forms import PersonForm
from flask_login import login_required


@bp.get("/")
@login_required
def index():
    q = request.args.get("q", "").strip()
    query = Person.query
    if q:
        like = f"%{q}%"
        query = query.filter(
            db.or_(
                Person.first_name.ilike(like),
                Person.last_name.ilike(like),
                Person.national_id.ilike(like),
            )
        )
    people = query.order_by(Person.last_name.asc(), Person.first_name.asc()).all()
    return render_template("person/index.html", people=people, q=q)


@bp.route("/crear", methods=["GET", "POST"])
@login_required
def create():
    form = PersonForm()
    if form.validate_on_submit():
        person = Person(
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            national_id=form.national_id.data,
            phone=form.phone.data,
            height_cm=form.height_cm.data,
            weight_kg=form.weight_kg.data,
            blood_type=form.blood_type.data,
            allergies=form.allergies.data,
            medical_condition=form.medical_condition.data,
            guardian_full_name=form.guardian_full_name.data,
            guardian_phone=form.guardian_phone.data,
            join_date=form.join_date.data,
            progress=form.progress.data,
        )
        db.session.add(person)
        db.session.commit()
        flash("Persona creada", "success")
        return redirect(url_for("person.index"))
    return render_template("person/form.html", form=form, is_edit=False)


@bp.route("/<int:person_id>/editar", methods=["GET", "POST"])
@login_required
def edit(person_id: int):
    person = Person.query.get_or_404(person_id)
    form = PersonForm(obj=person)
    if form.validate_on_submit():
        form.populate_obj(person)
        db.session.commit()
        flash("Persona actualizada", "success")
        return redirect(url_for("person.index"))
    return render_template("person/form.html", form=form, is_edit=True, person=person)


@bp.post("/<int:person_id>/eliminar")
@login_required
def delete(person_id: int):
    person = Person.query.get_or_404(person_id)
    db.session.delete(person)
    db.session.commit()
    flash("Persona eliminada", "success")
    return redirect(url_for("person.index"))


@bp.get("/<int:person_id>/hoja-de-vida")
@login_required
def resume(person_id: int):
    person = Person.query.get_or_404(person_id)
    return render_template("person/resume.html", person=person)
