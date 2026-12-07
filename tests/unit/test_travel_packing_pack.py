import pytest
from backend.app.modules.travel_tools import bag_balance, bag_capacity, packing_weight, locker_cost

@pytest.mark.parametrize("calculate, values, expected", [
    (bag_balance.calculate, {'people': '2', 'weight': '45', 'allowance': '20'}, '5.00 kg above assumed allowance'),
    (bag_capacity.calculate, {'bags': '2', 'capacity': '30', 'packed': '50'}, '10.00 litres free'),
    (packing_weight.calculate, {'clothes': '5', 'equipment': '2', 'other': '1'}, '8.00 kg total'),
    (locker_cost.calculate, {'bags': '2', 'hours': '4', 'rate': '10'}, 'INR 80.00 estimated'),
])
def test_calculation(calculate, values, expected):
    assert calculate(values) == expected
    with pytest.raises(ValueError):
        calculate({})
    for key in values:
        with pytest.raises(ValueError):
            calculate({**values, key: "-1"})
