from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from backend.app.extensions import db
from backend.app.models.crowd_report import CrowdReport


def observations(days=30, user_id=None):
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    query = select(CrowdReport).where(CrowdReport.observed_at >= cutoff)
    if user_id is None:
        query = query.where(CrowdReport.status == "approved")
    else:
        query = query.where(CrowdReport.user_id == user_id)
    return db.session.execute(query.order_by(CrowdReport.observed_at.desc())).scalars().all()


def crowd_trends_rows(days, train):
    rows = observations(days)
    return [row for row in rows if not train or row.train_number == train]


def station_stats_rows(days, train):
    rows = observations(days)
    return [row for row in rows if not train or row.train_number == train]


def coach_stats_rows(days, train):
    rows = observations(days)
    return [row for row in rows if not train or row.train_number == train]


def travel_advice_rows(days, train):
    rows = observations(days)
    return [row for row in rows if not train or row.train_number == train]
