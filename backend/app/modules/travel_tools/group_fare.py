"""Split a shared ticket expense equally."""
from .calculator_inputs import number, whole

def positive(values, key):
    count = whole(values, key, 1000000)
    if count == 0:
        raise ValueError(key)
    return count

def calculate(values):
    result = number(values, "fare") / positive(values, "people")
    return f"INR {result:,.2f} per traveller"
