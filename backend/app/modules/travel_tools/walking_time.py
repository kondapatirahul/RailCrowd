"""Station walking estimate planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    distance = number(values, 'distance', 20000)
    speed = number(values, 'speed', 300)
    if speed < 1:
        raise ValueError('speed')
    return f"{distance / speed:,.1f} minutes estimated"
