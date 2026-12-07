import pytest
from backend.app.modules.travel_tools.trip_savings import calculate

def test_estimate():
    assert calculate({'target': '1000', 'saved': '200', 'weeks': '4'}) == 'INR 200.00 per week'

def test_missing_values():
    with pytest.raises(ValueError):
        calculate({})
