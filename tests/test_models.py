from app.models import User


def test_set_and_check_password(app):
    with app.app_context():
        user = User(email="u@example.com", username="u")
        user.set_password("secret")
        assert user.check_password("secret")
        assert not user.check_password("wrong")


def test_password_is_hashed(app):
    with app.app_context():
        user = User(email="u@example.com", username="u")
        user.set_password("secret")
        assert user.password_hash != "secret"
