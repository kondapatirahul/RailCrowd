from .metrics import grouped

def build(rows):
    return grouped(rows, lambda r: r.observed_at.date().isoformat())
