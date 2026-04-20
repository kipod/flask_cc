import pytest

from app import create_app
from app import db as _db
from app.models import User


@pytest.fixture(scope="session")
def app():
    return create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False,
            "SECRET_KEY": "test-secret",
        }
    )


@pytest.fixture(autouse=True)
def reset_db(app):
    with app.app_context():
        _db.create_all()
        yield
        _db.session.remove()
        _db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def existing_user(app):
    with app.app_context():
        user = User(email="test@example.com", username="testuser")
        user.set_password("password123")
        _db.session.add(user)
        _db.session.commit()
    return {"email": "test@example.com", "password": "password123", "username": "testuser"}
