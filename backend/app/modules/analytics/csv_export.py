import csv
from io import StringIO
from flask import Response

def safe_cell(value):
    value = str(value)
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")) else value

def export_groups(groups, filename):
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Group", "Reports", "Busy reports", "Mean score", "Busy share (%)"])
    for label, stats in groups:
        writer.writerow([safe_cell(label), stats["count"], stats["busy"], stats["average"], stats["busy_percent"]])
    return Response(output.getvalue(), mimetype="text/csv", headers={"Content-Disposition": f"attachment; filename={filename}", "X-Content-Type-Options": "nosniff"})
