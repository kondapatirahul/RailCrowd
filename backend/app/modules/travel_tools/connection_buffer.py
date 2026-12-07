"""A negative result indicates insufficient transfer time."""
from .calculator_inputs import number, whole

def calculate(values):
    result = whole(values, "gap", 1000000) - whole(values, "transfer", 1000000)
    return f"{result} minutes of spare time"
