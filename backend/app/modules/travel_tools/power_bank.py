"""Device charging capacity planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    bank = number(values, 'bank', 100000)
    if bank < 1:
        raise ValueError('bank')
    device = number(values, 'device', 50000)
    if device < 1:
        raise ValueError('device')
    efficiency = number(values, 'efficiency', 100)
    if efficiency < 1:
        raise ValueError('efficiency')
    return f"{bank * efficiency / 100 / device:,.2f} equivalent full charges"
