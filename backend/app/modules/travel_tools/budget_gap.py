"""Budget balance planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    available = number(values, 'available', 1000000)
    planned = number(values, 'planned', 1000000)
    gap = available - planned
    return f"INR {abs(gap):,.2f} {'remaining' if gap >= 0 else 'shortfall'}"
