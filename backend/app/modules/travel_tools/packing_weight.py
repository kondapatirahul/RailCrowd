"""Packing weight total planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    clothes = number(values, 'clothes', 100)
    equipment = number(values, 'equipment', 100)
    other = number(values, 'other', 100)
    return f"{clothes + equipment + other:,.2f} kg total"
