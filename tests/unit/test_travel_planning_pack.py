import pytest
from backend.app.modules.travel_tools import walking_time, time_buffer, power_bank, distance_rate

@pytest.mark.parametrize("calculate, values, expected", [
    (walking_time.calculate, {'distance': '600', 'speed': '60'}, '10.0 minutes estimated'),
    (time_buffer.calculate, {'duration': '100', 'percent': '20'}, '20.0 extra minutes; 120.0 minutes total'),
    (power_bank.calculate, {'bank': '10000', 'device': '5000', 'efficiency': '80'}, '1.60 equivalent full charges'),
    (distance_rate.calculate, {'distance': '150', 'minutes': '120'}, '75.00 km/h average'),
])
def test_calculation(calculate, values, expected):
    assert calculate(values) == expected
    with pytest.raises(ValueError):
        calculate({})
    for key in values:
        with pytest.raises(ValueError):
            calculate({**values, key: "-1"})
