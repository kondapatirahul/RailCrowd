from .calculator_inputs import number, whole

def calculate(values):
    total = sum(number(values, k, 100) for k in ("bag1", "bag2", "other"))
    limit = number(values, "limit", 300)
    return f"{total:g} kg total; {abs(limit-total):g} kg " + ("remaining" if total <= limit else "over limit")
