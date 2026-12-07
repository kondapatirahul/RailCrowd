"""Delay tolerance planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    gap = whole(values, 'gap', 10080)
    delay = whole(values, 'delay', 10080)
    transfer = whole(values, 'transfer', 10080)
    margin = gap - delay - transfer
    return f"{abs(margin)} minutes {'remaining' if margin >= 0 else 'shortfall'}"
