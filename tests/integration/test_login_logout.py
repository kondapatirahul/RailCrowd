import pytest
from flask_login import current_user

from backend.app.extensions import db
from backend.app.models.user import User


@pytest.fixture
def passenger(app):
    with app.app_context():
        user = db.session.execute(
            db.select(User).where(User.username == "testpassenger")
        ).scalar_one()
        user.set_password("StrongPass123")
        db.session.commit()
        user_id = user.id
    return user_id


def _login(client, identifier, password="StrongPass123"):
    return client.post(
        "/login",
        data={
            "identifier": identifier,
            "password": password,
            "submit": "Sign in",
        },
        follow_redirects=True,
    )


def test_login_page_loads(client):
    response = client.get("/login")
    assert response.status_code == 200
    assert b"Welcome back" in response.data


def test_login_with_username(client, passenger):
    response = _login(client, "testpassenger")
    assert response.status_code == 200
    assert b"Welcome back" in response.data


def test_login_with_email(client, passenger):
    response = _login(client, "PASSENGER@example.com")
    assert response.status_code == 200
    assert b"Welcome back" in response.data


def test_invalid_password_does_not_authenticate(client, passenger):
    response = _login(client, "testpassenger", "incorrect")
    assert response.status_code == 200
    assert b"Invalid username/email or password" in response.data


def test_disabled_user_cannot_login(client, app, passenger):
    with app.app_context():
        user = db.session.get(User, passenger)
        user.is_enabled = False
        db.session.commit()

    response = _login(client, "testpassenger")
    assert response.status_code == 200
    assert b"account is currently disabled" in response.data


def test_external_next_url_is_rejected(client, passenger):
    response = client.post(
        "/login?next=https://example.com",
        data={"identifier": "testpassenger", "password": "StrongPass123"},
        follow_redirects=False,
    )
    assert response.status_code in (302, 303)
    assert response.headers["Location"].startswith("/")
    assert "example.com" not in response.headers["Location"]


def test_logout_requires_authenticated_user(client, passenger):
    response = client.post("/logout", follow_redirects=False)
    assert response.status_code in (302, 303)
    assert "/login" in response.headers["Location"]


def test_logout_clears_session(client, passenger):
    _login(client, "testpassenger")
    response = client.post("/logout", follow_redirects=True)
    assert response.status_code == 200
    assert b"You have been signed out" in response.data

@pytest.mark.parametrize(
    "next_url",
    ["//evil.example/path", "/%5C%5Cevil.example/path"],
)
def test_scheme_relative_and_backslash_redirects_are_rejected(
    client, passenger, next_url
):
    response = client.post(
        f"/login?next={next_url}",
        data={"identifier": "testpassenger", "password": "StrongPass123"},
        follow_redirects=False,
    )

    assert response.status_code in (302, 303)
    assert response.headers["Location"].startswith("/")
    assert "evil.example" not in response.headers["Location"]


def test_safe_local_next_url_is_preserved(client, passenger):
    response = client.post(
        "/login?next=/health/live",
        data={"identifier": "testpassenger", "password": "StrongPass123"},
        follow_redirects=False,
    )

    assert response.status_code in (302, 303)
    assert response.headers["Location"] == "/health/live"
