from collections import Counter, defaultdict

LEVELS = {"Low": 1, "Moderate": 2, "High": 3, "Very High": 4}


def summarize(rows):
    counts = Counter(row.crowd_level for row in rows)
    total = len(rows)
    return {"count": total, "busy": counts["High"] + counts["Very High"],
            "busy_percent": round(100 * (counts["High"] + counts["Very High"]) / total, 1) if total else 0,
            "average": round(sum(LEVELS.get(row.crowd_level, 0) for row in rows) / total, 2) if total else None}


def grouped(rows, key):
    buckets = defaultdict(list)
    for row in rows:
        buckets[key(row)].append(row)
    return [(label, summarize(items)) for label, items in sorted(buckets.items())]
