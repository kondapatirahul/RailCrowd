import pytest
from backend.app.modules.travel_tools.luggage import calculate

def test_estimate():
    assert calculate({'bag1': '5', 'bag2': '8', 'other': '2', 'limit': '20'}) == '15 kg total; 5 kg remaining'

def test_invalid():
    with pytest.raises(ValueError):
        calculate({})
