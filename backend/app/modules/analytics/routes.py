from flask import render_template, request
from flask_login import current_user, login_required
from . import analytics_bp
from .repository import observations
from .metrics import grouped


def period():
    return request.args.get("days", 30, type=int) if request.args.get("days", 30, type=int) in (7, 30, 90) else 30


@analytics_bp.get("/history")
@login_required
def history():
    days = period()
    rows = observations(days, current_user.id)
    return render_template("analytics/history.html", days=days, rows=rows, groups=grouped(rows, lambda r: r.status))


@analytics_bp.get("/crowd_trends")
def crowd_trends():
    from .crowd_trends import build
    from .repository import crowd_trends_rows
    days = period()
    train = request.args.get("train", "").strip()[:10]
    groups = build(crowd_trends_rows(days, train))
    return render_template("analytics/crowd_trends.html", days=days, train=train, groups=groups)


@analytics_bp.get("/crowd_trends.csv")
def crowd_trends_csv():
    import csv
    from io import StringIO
    from flask import Response
    from .crowd_trends import build
    from .repository import crowd_trends_rows
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Group", "Reports", "Busy reports", "Mean score"])
    for label, stats in build(crowd_trends_rows(period(), request.args.get("train", "").strip()[:10])):
        safe_label = "'" + label if label.startswith(("=", "+", "-", "@", "\t", "\r")) else label
        writer.writerow([safe_label, stats["count"], stats["busy"], stats["average"]])
    return Response(output.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=crowd_trends.csv"})


@analytics_bp.get("/station_stats")
def station_stats():
    from .station_stats import build
    from .repository import station_stats_rows
    days = period()
    train = request.args.get("train", "").strip()[:10]
    groups = build(station_stats_rows(days, train))
    return render_template("analytics/station_stats.html", days=days, train=train, groups=groups)


@analytics_bp.get("/station_stats.csv")
def station_stats_csv():
    import csv
    from io import StringIO
    from flask import Response
    from .station_stats import build
    from .repository import station_stats_rows
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Group", "Reports", "Busy reports", "Mean score"])
    for label, stats in build(station_stats_rows(period(), request.args.get("train", "").strip()[:10])):
        safe_label = "'" + label if label.startswith(("=", "+", "-", "@", "\t", "\r")) else label
        writer.writerow([safe_label, stats["count"], stats["busy"], stats["average"]])
    return Response(output.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=station_stats.csv"})


@analytics_bp.get("/coach_stats")
def coach_stats():
    from .coach_stats import build
    from .repository import coach_stats_rows
    days = period()
    train = request.args.get("train", "").strip()[:10]
    groups = build(coach_stats_rows(days, train))
    return render_template("analytics/coach_stats.html", days=days, train=train, groups=groups)


@analytics_bp.get("/coach_stats.csv")
def coach_stats_csv():
    import csv
    from io import StringIO
    from flask import Response
    from .coach_stats import build
    from .repository import coach_stats_rows
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Group", "Reports", "Busy reports", "Mean score"])
    for label, stats in build(coach_stats_rows(period(), request.args.get("train", "").strip()[:10])):
        safe_label = "'" + label if label.startswith(("=", "+", "-", "@", "\t", "\r")) else label
        writer.writerow([safe_label, stats["count"], stats["busy"], stats["average"]])
    return Response(output.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=coach_stats.csv"})


@analytics_bp.get("/travel_advice")
def travel_advice():
    from .travel_advice import build
    from .repository import travel_advice_rows
    days = period()
    train = request.args.get("train", "").strip()[:10]
    groups = build(travel_advice_rows(days, train))
    return render_template("analytics/travel_advice.html", days=days, train=train, groups=groups)


@analytics_bp.get("/travel_advice.csv")
def travel_advice_csv():
    import csv
    from io import StringIO
    from flask import Response
    from .travel_advice import build
    from .repository import travel_advice_rows
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Group", "Reports", "Busy reports", "Mean score"])
    for label, stats in build(travel_advice_rows(period(), request.args.get("train", "").strip()[:10])):
        safe_label = "'" + label if label.startswith(("=", "+", "-", "@", "\t", "\r")) else label
        writer.writerow([safe_label, stats["count"], stats["busy"], stats["average"]])
    return Response(output.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=travel_advice.csv"})
