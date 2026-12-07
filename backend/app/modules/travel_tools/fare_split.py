"""Split a fare exactly in whole paise without losing rounding remainders."""
from decimal import Decimal
from .calculator_inputs import number, whole


def calculate(values):
    total = number(values, 'total')
    people = whole(values, 'people', 100)
    paise = total * 100
    if not people or paise != paise.to_integral_value():
        raise ValueError('whole paise and a positive group size required')
    base, remainder = divmod(int(paise), people)
    cost = Decimal(base) / 100
    if remainder:
        return f'{people - remainder} pay INR {cost:,.2f}; {remainder} pay INR {cost + Decimal("0.01"):,.2f}'
    return f'{people} pay INR {cost:,.2f} each'
