"""Multi-leg journey duration planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    first = whole(values, 'first', 10080)
    second = whole(values, 'second', 10080)
    wait = whole(values, 'wait', 10080)
    h, mi = divmod(first + second + wait, 60)
    return f"{h} hours {mi} minutes"
