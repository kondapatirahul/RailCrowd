import pytest
from backend.app.modules.travel_tools.duration import calculate

def test_estimate():
    assert calculate({'hours': '2', 'minutes': '30', 'waiting': '45'}) == '3 hours 15 minutes'

def test_invalid():
    with pytest.raises(ValueError):
        calculate({})
