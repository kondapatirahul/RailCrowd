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
    return filtered_observations(days, train)


def station_stats_rows(days, train):
    return filtered_observations(days, train)


def coach_stats_rows(days, train):
    return filtered_observations(days, train)


def travel_advice_rows(days, train):
    return filtered_observations(days, train)


def filtered_observations(days, train):
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    query = select(CrowdReport).where(CrowdReport.observed_at >= cutoff, CrowdReport.status == "approved")
    if train:
        query = query.where(CrowdReport.train_number == train)
    return db.session.execute(query.order_by(CrowdReport.observed_at.desc())).scalars().all()
