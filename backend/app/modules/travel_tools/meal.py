"""Estimate a group's meal costs for a journey."""
from .calculator_inputs import number, whole


def calculate(values):
    people = whole(values, 'people', 100)
    meals = whole(values, 'meals', 30)
    price = number(values, 'price', 10000)
    if not people or not meals:
        raise ValueError('positive counts required')
    return f'{people * meals} meals; INR {people * meals * price:,.2f} total'
