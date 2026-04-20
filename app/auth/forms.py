from typing import cast

from flask_babel import lazy_gettext as _lazy_gettext
from flask_wtf import FlaskForm
from wtforms import Field, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError

from app.models import User


def _l(s: str) -> str:
    return cast(str, _lazy_gettext(s))


class RegisterForm(FlaskForm):  # type: ignore[misc]
    username = StringField(
        _l("Username"),
        validators=[
            DataRequired(_l("This field is required.")),
            Length(3, 100, message=_l("Must be between 3 and 100 characters.")),
        ],
    )
    email = StringField(
        _l("Email"),
        validators=[
            DataRequired(_l("This field is required.")),
            Email(_l("Invalid email address.")),
        ],
    )
    password = PasswordField(
        _l("Password"),
        validators=[
            DataRequired(_l("This field is required.")),
            Length(8, message=_l("Password must be at least 8 characters.")),
        ],
    )
    password2 = PasswordField(
        _l("Confirm Password"),
        validators=[
            DataRequired(_l("This field is required.")),
            EqualTo("password", message=_l("Passwords must match.")),
        ],
    )
    submit = SubmitField(_l("Register"))

    def validate_email(self, field: Field) -> None:
        if User.query.filter_by(email=field.data).first():
            raise ValidationError(_l("This email is already registered."))

    def validate_username(self, field: Field) -> None:
        if User.query.filter_by(username=field.data).first():
            raise ValidationError(_l("This username is already taken."))


class LoginForm(FlaskForm):  # type: ignore[misc]
    email = StringField(
        _l("Email"),
        validators=[
            DataRequired(_l("This field is required.")),
            Email(_l("Invalid email address.")),
        ],
    )
    password = PasswordField(
        _l("Password"),
        validators=[
            DataRequired(_l("This field is required.")),
        ],
    )
    submit = SubmitField(_l("Log In"))
