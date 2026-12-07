from .calculator_inputs import number, whole

def calculate(values):
    remaining = whole(values, "minutes", 10080) - whole(values, "transfer", 10080) - whole(values, "buffer", 10080)
    return f"{remaining} minutes available" if remaining >= 0 else f"Leave now: {abs(remaining)} minutes short"
