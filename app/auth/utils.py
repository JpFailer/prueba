from __future__ import annotations
from functools import wraps
from flask import redirect, url_for, flash
from flask_login import current_user


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated:
            flash("Debe iniciar sesión", "warning")
            return redirect(url_for("auth.login"))
        if not getattr(current_user, "is_admin", False):
            flash("No tiene permisos de administrador", "danger")
            return redirect(url_for("person.index"))
        return view_func(*args, **kwargs)

    return wrapper
