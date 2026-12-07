"""Estimate weekly savings needed for your trip."""
from .calculator_inputs import number, whole

def positive(values, key):
    count = whole(values, key, 1000000)
    if count == 0:
        raise ValueError(key)
    return count

def calculate(values):
    result = max(0, number(values, "target") - number(values, "saved")) / positive(values, "weeks")
    return f"INR {result:,.2f} per week"
