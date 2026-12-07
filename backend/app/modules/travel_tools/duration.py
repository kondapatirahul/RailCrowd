from .calculator_inputs import number, whole

def calculate(values):
    total = whole(values, "hours", 168)*60 + whole(values, "minutes", 59) + whole(values, "waiting", 10080)
    return f"{total // 60} hours {total % 60} minutes"
