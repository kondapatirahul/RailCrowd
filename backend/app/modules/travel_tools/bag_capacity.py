"""Bag capacity planner planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    bags = whole(values, 'bags', 100)
    if bags < 1:
        raise ValueError('bags')
    capacity = number(values, 'capacity', 300)
    if capacity < 1:
        raise ValueError('capacity')
    packed = number(values, 'packed', 30000)
    gap = bags * capacity - packed
    return f"{abs(gap):,.2f} litres {'free' if gap >= 0 else 'over capacity'}"
