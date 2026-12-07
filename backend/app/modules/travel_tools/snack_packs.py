"""Group snack packing planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    people = whole(values, 'people', 100)
    if people < 1:
        raise ValueError('people')
    servings = whole(values, 'servings', 50)
    if servings < 1:
        raise ValueError('servings')
    pack = whole(values, 'pack', 100)
    if pack < 1:
        raise ValueError('pack')
    total = people * servings
    packs = (total + pack - 1) // pack
    return f"{packs} packs; {packs * pack - total} extra servings"
