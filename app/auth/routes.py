from __future__ import annotations
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from . import bp
from ..forms import LoginForm
from ..models import User
from werkzeug.security import check_password_hash


@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("person.index"))
    form = LoginForm()
    if form.validate_on_submit():
        username_or_email = form.username_or_email.data.strip()
        user = (
            User.query.filter((User.username == username_or_email) | (User.email == username_or_email))
            .first()
        )
        if user and check_password_hash(user.password_hash, form.password.data):
            login_user(user, remember=form.remember.data)
            flash("Bienvenido", "success")
            next_url = request.args.get("next") or url_for("person.index")
            return redirect(next_url)
        flash("Credenciales inválidas", "danger")
    return render_template("auth/login.html", form=form)


@bp.get("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada", "success")
    return redirect(url_for("auth.login"))
