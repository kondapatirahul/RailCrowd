import pytest
from backend.app.modules.travel_tools.water import calculate

def test_estimate():
    assert calculate({'people': '2', 'bottles': '3', 'size': '500'}) == '6 bottles (3 litres)'

def test_invalid():
    with pytest.raises(ValueError):
        calculate({})
