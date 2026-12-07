import pytest
from backend.app.modules.travel_tools.departure import calculate

def test_estimate():
    assert calculate({'minutes': '90', 'transfer': '30', 'buffer': '15'}) == '45 minutes available'

def test_invalid():
    with pytest.raises(ValueError):
        calculate({})
