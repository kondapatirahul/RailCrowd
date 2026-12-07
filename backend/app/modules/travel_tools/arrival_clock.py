"""Estimated arrival clock planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    hour = whole(values, 'hour', 23)
    minute = whole(values, 'minute', 59)
    elapsed = whole(values, 'elapsed', 10080)
    days, clock = divmod(hour * 60 + minute + elapsed, 1440)
    h, mi = divmod(clock, 60)
    return f"{h:02d}:{mi:02d}, day +{days}"
