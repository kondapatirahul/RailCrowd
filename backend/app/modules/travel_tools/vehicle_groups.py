"""Station pickup vehicles planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    people = whole(values, 'people', 500)
    if people < 1:
        raise ValueError('people')
    seats = whole(values, 'seats', 100)
    if seats < 1:
        raise ValueError('seats')
    cost = number(values, 'cost', 100000)
    vehicles = (people + seats - 1) // seats
    return f"{vehicles} vehicles; INR {vehicles * cost:,.2f} total"
