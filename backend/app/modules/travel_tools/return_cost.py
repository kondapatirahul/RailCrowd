"""Round trip budget planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    outbound = number(values, 'outbound', 100000)
    return_fare = number(values, 'return_fare', 100000)
    extras = number(values, 'extras', 100000)
    return f"INR {outbound + return_fare + extras:,.2f} total"
