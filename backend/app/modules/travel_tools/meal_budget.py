"""Estimate food expenses for the whole group."""
from .calculator_inputs import number, whole

def calculate(values):
    result = whole(values, "people", 1000000) * whole(values, "meals", 1000000) * number(values, "price")
    return f"INR {result:,.2f}"
