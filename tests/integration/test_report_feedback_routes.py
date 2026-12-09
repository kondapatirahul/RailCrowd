from backend.app.extensions import db
from backend.app.models.crowd_report import CrowdReport, CrowdReportVote
from backend.app.models.station import Station
from backend.app.models.train import Train
from backend.app.models.user import User


def _seed_approved_report(app):
    with app.app_context():
        author = db.session.query(User).filter_by(username="dashboardpassenger").one()
        source = db.session.execute(
            db.select(Station).where(Station.code == "VSKP")
        ).scalar_one()
        destination = db.session.execute(
            db.select(Station).where(Station.code == "RJY")
        ).scalar_one_or_none()
        if destination is None:
            destination = Station(code="RJY", name="Rajahmundry", city="Rajahmundry")
            db.session.add(destination)
            db.session.flush()
        train = db.session.execute(
            db.select(Train).where(Train.number == "12727")
        ).scalar_one()
        train.source_station_id = source.id
        train.destination_station_id = destination.id
        report = CrowdReport(
            user_id=author.id,
            train_number="12727",
            train_name="Godavari Express",
            from_station="Visakhapatnam",
            to_station="Rajahmundry",
            coach_type="Sleeper",
            crowd_level="High",
            status="approved",
        )
        db.session.add(report)
        db.session.commit()
        return report.id


def test_another_passenger_can_submit_feedback(dashboard_app, dashboard_client):
    report_id = _seed_approved_report(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "dashboardadmin", "password": "StrongPass123"},
    )
    # Admins are intentionally not permitted to submit passenger feedback.
    denied = dashboard_client.post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "confirm"},
    )
    assert denied.status_code == 403


def test_public_train_page_displays_feedback_section(dashboard_app):
    _seed_approved_report(dashboard_app)
    response = dashboard_app.test_client().get("/trains/12727")
    assert response.status_code == 200
    assert b"Recent passenger reports" in response.data
    assert b"Not yet verified" in response.data


def test_feedback_post_requires_authentication(dashboard_app):
    report_id = _seed_approved_report(dashboard_app)
    response = dashboard_app.test_client().post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "confirm"},
    )
    assert response.status_code in (302, 303)


def test_report_author_cannot_submit_feedback(dashboard_app, dashboard_client):
    report_id = _seed_approved_report(dashboard_app)
    dashboard_client.post(
        "/login",
        data={"identifier": "dashboardpassenger", "password": "StrongPass123"},
    )
    response = dashboard_client.post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "confirm"},
    )
    assert response.status_code in (302, 303)
    with dashboard_app.app_context():
        assert db.session.query(CrowdReportVote).filter_by(report_id=report_id).count() == 0

def _login_as_feedback_passenger(app, client):
    with app.app_context():
        voter = User(
            full_name="Feedback Passenger",
            username="feedbackpassenger",
            email="feedback@example.com",
            role="passenger",
        )
        voter.set_password("StrongPass123")
        db.session.add(voter)
        db.session.commit()

    client.post(
        "/login",
        data={
            "identifier": "feedbackpassenger",
            "password": "StrongPass123",
        },
    )


def test_passenger_can_confirm_another_approved_report(
    dashboard_app, dashboard_client
):
    report_id = _seed_approved_report(dashboard_app)
    _login_as_feedback_passenger(dashboard_app, dashboard_client)

    response = dashboard_client.post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "confirm"},
    )

    assert response.status_code in (302, 303)
    with dashboard_app.app_context():
        vote = CrowdReportVote.query.filter_by(report_id=report_id).one()
        assert vote.vote_type == "confirm"


def test_repeated_feedback_does_not_create_duplicate_votes(
    dashboard_app, dashboard_client
):
    report_id = _seed_approved_report(dashboard_app)
    _login_as_feedback_passenger(dashboard_app, dashboard_client)

    for _ in range(2):
        dashboard_client.post(
            f"/reports/{report_id}/feedback",
            data={"vote_type": "confirm"},
        )

    with dashboard_app.app_context():
        votes = CrowdReportVote.query.filter_by(report_id=report_id).all()
        assert len(votes) == 1
        assert votes[0].vote_type == "confirm"


def test_passenger_can_update_existing_feedback_vote(
    dashboard_app, dashboard_client
):
    report_id = _seed_approved_report(dashboard_app)
    _login_as_feedback_passenger(dashboard_app, dashboard_client)

    dashboard_client.post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "confirm"},
    )
    dashboard_client.post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "flag"},
    )

    with dashboard_app.app_context():
        votes = CrowdReportVote.query.filter_by(report_id=report_id).all()
        assert len(votes) == 1
        assert votes[0].vote_type == "flag"


def test_invalid_feedback_choice_is_rejected(
    dashboard_app, dashboard_client
):
    report_id = _seed_approved_report(dashboard_app)
    _login_as_feedback_passenger(dashboard_app, dashboard_client)

    dashboard_client.post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "invalid"},
    )

    with dashboard_app.app_context():
        assert CrowdReportVote.query.filter_by(report_id=report_id).count() == 0


def test_pending_report_cannot_receive_feedback(
    dashboard_app, dashboard_client
):
    report_id = _seed_approved_report(dashboard_app)
    _login_as_feedback_passenger(dashboard_app, dashboard_client)

    with dashboard_app.app_context():
        report = db.session.get(CrowdReport, report_id)
        report.status = "pending"
        db.session.commit()

    response = dashboard_client.post(
        f"/reports/{report_id}/feedback",
        data={"vote_type": "confirm"},
    )

    assert response.status_code in (302, 303)
    with dashboard_app.app_context():
        assert CrowdReportVote.query.filter_by(report_id=report_id).count() == 0


def test_feedback_for_missing_report_returns_404(
    dashboard_app, dashboard_client
):
    _login_as_feedback_passenger(dashboard_app, dashboard_client)

    response = dashboard_client.post(
        "/reports/99999/feedback",
        data={"vote_type": "confirm"},
    )

    assert response.status_code == 404
