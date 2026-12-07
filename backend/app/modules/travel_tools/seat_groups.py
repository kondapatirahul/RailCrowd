"""Group seating blocks planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    people = whole(values, 'people', 500)
    if people < 1:
        raise ValueError('people')
    block = whole(values, 'block', 100)
    if block < 1:
        raise ValueError('block')
    blocks = (people + block - 1) // block
    return f"{blocks} blocks needed; {blocks * block - people} unused places"
