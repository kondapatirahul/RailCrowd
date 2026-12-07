import pytest
from backend.app.modules.travel_tools.connection_buffer import calculate

def test_estimate():
    assert calculate({'gap': '45', 'transfer': '20'}) == '25 minutes of spare time'

def test_missing_values():
    with pytest.raises(ValueError):
        calculate({})
