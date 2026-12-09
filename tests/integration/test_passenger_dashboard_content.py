"""Content and data-safety tests for the passenger dashboard."""

from backend.app.extensions import db
from backend.app.models.user import User


def _create_account(app):
    with app.app_context():
        user = User(
            full_name="Rahul Passenger",
            username="rahulpassenger",
            email="rahul@example.com",
            role="passenger",
        )
        user.set_password("StrongPass123")
        db.session.add(user)
        db.session.commit()


def test_dashboard_shows_account_information(dashboard_app, dashboard_client):
    _create_account(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "rahulpassenger", "password": "StrongPass123"},
    )

    response = dashboard_client.get("/dashboard")
    assert response.status_code == 200
    assert b"Rahul Passenger" in response.data
    assert b"@rahulpassenger" in response.data
    assert b"rahul@example.com" in response.data


def test_dashboard_discloses_community_data_limitations(dashboard_app, dashboard_client):
    _create_account(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "rahulpassenger", "password": "StrongPass123"},
    )

    response = dashboard_client.get("/dashboard")
    assert b"not official occupancy data" in response.data.lower()


def test_dashboard_does_not_claim_fake_contribution_count(dashboard_app, dashboard_client):
    _create_account(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "rahulpassenger", "password": "StrongPass123"},
    )

    response = dashboard_client.get("/dashboard")
    assert b">0<" in response.data
    assert b"0 reports" not in response.data.lower()


def test_dashboard_shows_email_verification_status(dashboard_app, dashboard_client):
    _create_account(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "rahulpassenger", "password": "StrongPass123"},
    )

    response = dashboard_client.get("/dashboard")
    assert response.status_code == 200
    assert b"Email verification" in response.data
    assert b"Not verified" in response.data


def test_dashboard_shows_verified_email_status(dashboard_app, dashboard_client):
    _create_account(dashboard_app)
    with dashboard_app.app_context():
        user = User.query.filter_by(username="rahulpassenger").first()
        user.is_email_verified = True
        db.session.commit()

    dashboard_client.post(
        "/login",
        data={"identifier": "rahulpassenger", "password": "StrongPass123"},
    )
    response = dashboard_client.get("/dashboard")
    assert response.status_code == 200
    assert b"Email verification" in response.data
    assert b"Verified" in response.data
    assert b"Not verified" not in response.data


def test_dashboard_shows_passenger_account_type(dashboard_app, dashboard_client):
    _create_account(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "rahulpassenger", "password": "StrongPass123"},
    )

    response = dashboard_client.get("/dashboard")
    assert response.status_code == 200
    assert b"Account type" in response.data
    assert b"Passenger" in response.data


def test_dashboard_shows_all_quick_action_links(dashboard_app, dashboard_client):
    _create_account(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "rahulpassenger", "password": "StrongPass123"},
    )

    response = dashboard_client.get("/dashboard")
    assert response.status_code == 200
    assert b"Report train crowd" in response.data
    assert b"My contributions" in response.data
    assert b"Find trains" in response.data
    assert b"/reports/new" in response.data
    assert b"/reports/mine" in response.data
    assert b"/trains/" in response.data
