"""Group luggage balance planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    people = whole(values, 'people', 100)
    if people < 1:
        raise ValueError('people')
    weight = number(values, 'weight', 10000)
    allowance = number(values, 'allowance', 1000)
    gap = people * allowance - weight
    return f"{abs(gap):,.2f} kg {'remaining' if gap >= 0 else 'above assumed allowance'}"
