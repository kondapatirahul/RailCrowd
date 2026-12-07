"""Estimated trip average speed planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    distance = number(values, 'distance', 20000)
    minutes = whole(values, 'minutes', 10080)
    if minutes < 1:
        raise ValueError('minutes')
    return f"{distance * 60 / minutes:,.2f} km/h average"
