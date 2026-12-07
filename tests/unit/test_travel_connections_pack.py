import pytest
from backend.app.modules.travel_tools import transfer_margin, arrival_clock, delay_margin, journey_legs

@pytest.mark.parametrize("calculate, values, expected", [
    (transfer_margin.calculate, {'gap': '45', 'walk': '15', 'buffer': '10'}, '20 minutes spare'),
    (arrival_clock.calculate, {'hour': '23', 'minute': '30', 'elapsed': '90'}, '01:00, day +1'),
    (delay_margin.calculate, {'gap': '40', 'delay': '30', 'transfer': '20'}, '10 minutes shortfall'),
    (journey_legs.calculate, {'first': '60', 'second': '90', 'wait': '20'}, '2 hours 50 minutes'),
])
def test_calculation(calculate, values, expected):
    assert calculate(values) == expected
    with pytest.raises(ValueError):
        calculate({})
    for key in values:
        with pytest.raises(ValueError):
            calculate({**values, key: "-1"})
