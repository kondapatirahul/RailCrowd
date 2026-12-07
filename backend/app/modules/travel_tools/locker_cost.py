"""Luggage storage estimate planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    bags = whole(values, 'bags', 100)
    if bags < 1:
        raise ValueError('bags')
    hours = whole(values, 'hours', 168)
    if hours < 1:
        raise ValueError('hours')
    rate = number(values, 'rate', 10000)
    return f"INR {bags * hours * rate:,.2f} estimated"
