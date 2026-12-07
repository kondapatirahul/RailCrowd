"""Emergency spending reserve planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    base = number(values, 'base', 1000000)
    percent = number(values, 'percent', 100)
    reserve = base * percent / 100
    return f"INR {reserve:,.2f} reserve; INR {base + reserve:,.2f} including reserve"
