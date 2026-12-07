import pytest
from backend.app.modules.travel_tools.seat_capacity import calculate

def test_estimate():
    assert calculate({'capacity': '80', 'occupied': '65'}) == '15 seats remaining'

def test_missing_values():
    with pytest.raises(ValueError):
        calculate({})
