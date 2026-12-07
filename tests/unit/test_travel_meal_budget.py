import pytest
from backend.app.modules.travel_tools.meal_budget import calculate

def test_estimate():
    assert calculate({'people': '2', 'meals': '3', 'price': '100'}) == 'INR 600.00'

def test_missing_values():
    with pytest.raises(ValueError):
        calculate({})
