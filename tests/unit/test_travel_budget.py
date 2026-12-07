import pytest
from backend.app.modules.travel_tools.budget import calculate

def test_estimate():
    assert calculate({'fare': '100', 'food': '50', 'transport': '20', 'extra': '10'}) == 'INR 180.00'

def test_invalid():
    with pytest.raises(ValueError):
        calculate({})
