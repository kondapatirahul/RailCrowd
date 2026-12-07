"""Shared expense settlement planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    total = number(values, 'total', 1000000)
    people = whole(values, 'people', 100)
    if people < 1:
        raise ValueError('people')
    paid = number(values, 'paid', 1000000)
    if paid > total:
        raise ValueError("payment exceeds total")
    share = total / people
    gap = paid - share
    return f"INR {share:,.2f} approximate share; INR {abs(gap):,.2f} {'to receive' if gap >= 0 else 'to pay'}"
