"""Connection time margin planning calculation."""
from .calculator_inputs import number, whole


def calculate(values):
    gap = whole(values, 'gap', 10080)
    walk = whole(values, 'walk', 10080)
    buffer = whole(values, 'buffer', 10080)
    margin = gap - walk - buffer
    return f"{abs(margin)} minutes {'spare' if margin >= 0 else 'short'}"
