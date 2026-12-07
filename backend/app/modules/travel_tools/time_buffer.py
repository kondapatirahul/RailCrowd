"""Journey buffer estimate planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    duration = whole(values, 'duration', 10080)
    percent = number(values, 'percent', 100)
    extra = duration * percent / 100
    return f"{extra:,.1f} extra minutes; {duration + extra:,.1f} minutes total"
