"""Daily spending budget planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    days = whole(values, 'days', 90)
    if days < 1:
        raise ValueError('days')
    daily = number(values, 'daily', 100000)
    fixed = number(values, 'fixed', 100000)
    return f"INR {days * daily + fixed:,.2f} total"
