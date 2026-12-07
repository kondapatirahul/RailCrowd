from decimal import Decimal, InvalidOperation

def number(values, key, maximum=1000000):
    try:
        raw = str(values.get(key, "")).strip()
        if len(raw) > 64 or "e" in raw.lower():
            raise ValueError(key)
        value = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError(key) from exc
    if not value.is_finite() or not 0 <= value <= maximum:
        raise ValueError(key)
    return value

def whole(values, key, maximum):
    value = number(values, key, maximum)
    if value != value.to_integral_value():
        raise ValueError(key)
    return int(value)
