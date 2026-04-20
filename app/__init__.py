import os

from dotenv import load_dotenv
from flask import Flask, request, session
from flask_babel import Babel
from flask_babel import lazy_gettext as _l
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

db = SQLAlchemy()
login_manager = LoginManager()

babel = Babel()

SUPPORTED_LOCALES = ["en", "uk", "es"]


def get_locale() -> str:
    lang = session.get("lang")
    if lang in SUPPORTED_LOCALES:
        return str(lang)
    return request.accept_languages.best_match(SUPPORTED_LOCALES, default="en")


def create_app(config: dict[str, object] | None = None) -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///:memory:")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["BABEL_DEFAULT_LOCALE"] = "en"
    app.config["BABEL_SUPPORTED_LOCALES"] = SUPPORTED_LOCALES

    if config:
        app.config.update(config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"  # pyright: ignore[reportAttributeAccessIssue]
    login_manager.login_message = _l("Please log in to access this page.")  # pyright: ignore[reportAttributeAccessIssue]
    login_manager.login_message_category = "warning"
    babel.init_app(app, locale_selector=get_locale)

    @app.context_processor
    def inject_locale() -> dict[str, str]:  # pyright: ignore[reportUnusedFunction]
        from flask_babel import get_locale as _get_locale

        return {"current_locale": str(_get_locale())}

    from app.auth import bp as auth_bp

    app.register_blueprint(auth_bp)

    from app.main import bp as main_bp

    app.register_blueprint(main_bp)

    return app
