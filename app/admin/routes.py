from __future__ import annotations
from flask import render_template
from flask_login import login_required
from ..auth.utils import admin_required
from ..models import User
from flask import render_template, request, redirect, url_for, flash
from ..extensions import db
from ..forms import UserCreateForm
from . import bp


@bp.get("/")
@login_required
@admin_required
def index():
    users = User.query.order_by(User.username.asc()).all()
    return render_template("admin/index.html", users=users)


@bp.post("/toggle-admin/<int:user_id>")
@login_required
@admin_required
def toggle_admin(user_id: int):
    user = User.query.get_or_404(user_id)
    user.is_admin = not user.is_admin
    db.session.commit()
    flash("Permisos actualizados", "success")
    return redirect(url_for("admin.index"))


@bp.route("/usuarios/crear", methods=["GET", "POST"])
@login_required
@admin_required
def create_user():
    form = UserCreateForm()
    if form.validate_on_submit():
        from werkzeug.security import generate_password_hash
        user = User(
            username=form.username.data.strip(),
            email=form.email.data.strip() if form.email.data else None,
            password_hash=generate_password_hash(form.password.data),
            is_admin=form.is_admin.data,
        )
        db.session.add(user)
        db.session.commit()
        flash("Usuario creado", "success")
        return redirect(url_for("admin.index"))
    return render_template("admin/create_user.html", form=form)
