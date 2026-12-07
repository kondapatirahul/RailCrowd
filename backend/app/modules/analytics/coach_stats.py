from .metrics import grouped

def build(rows):
    return grouped(rows, lambda r: r.coach_type)
