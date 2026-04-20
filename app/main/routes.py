from flask import redirect, render_template, request, session, url_for
from flask.typing import ResponseReturnValue
from flask_login import current_user, login_required

from app import SUPPORTED_LOCALES
from app.main import bp


@bp.route("/")
def index() -> ResponseReturnValue:
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return redirect(url_for("auth.login"))


@bp.route("/dashboard")
@login_required
def dashboard() -> ResponseReturnValue:
    return render_template("main/dashboard.html")


@bp.route("/set-language/<lang>")
def set_language(lang: str) -> ResponseReturnValue:
    if lang in SUPPORTED_LOCALES:
        session["lang"] = lang
    return redirect(request.referrer or url_for("main.index"))
