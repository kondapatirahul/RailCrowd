from .calculator_inputs import number, whole

def calculate(values):
    return f"INR {sum(number(values, k) for k in ('fare', 'food', 'transport', 'extra')):,.2f}"
