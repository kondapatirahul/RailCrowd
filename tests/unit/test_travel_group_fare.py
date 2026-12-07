import pytest
from backend.app.modules.travel_tools.group_fare import calculate

def test_estimate():
    assert calculate({'fare': '600', 'people': '3'}) == 'INR 200.00 per traveller'

def test_missing_values():
    with pytest.raises(ValueError):
        calculate({})
