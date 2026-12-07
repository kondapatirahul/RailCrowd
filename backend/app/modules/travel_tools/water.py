from .calculator_inputs import number, whole

def calculate(values):
    people = whole(values, "people", 100)
    bottles = whole(values, "bottles", 100)
    size = whole(values, "size", 5000)
    if min(people, bottles, size) < 1: raise ValueError("positive values required")
    return f"{people*bottles} bottles ({people*bottles*size/1000:g} litres)"
