import pytest
from backend.app.modules.travel_tools import seat_groups, snack_packs, shared_balance, vehicle_groups

@pytest.mark.parametrize("calculate, values, expected", [
    (seat_groups.calculate, {'people': '10', 'block': '4'}, '3 blocks needed; 2 unused places'),
    (snack_packs.calculate, {'people': '3', 'servings': '2', 'pack': '4'}, '2 packs; 2 extra servings'),
    (shared_balance.calculate, {'total': '900', 'people': '3', 'paid': '500'}, 'INR 300.00 approximate share; INR 200.00 to receive'),
    (vehicle_groups.calculate, {'people': '7', 'seats': '4', 'cost': '200'}, '2 vehicles; INR 400.00 total'),
])
def test_calculation(calculate, values, expected):
    assert calculate(values) == expected
    with pytest.raises(ValueError):
        calculate({})
    for key in values:
        with pytest.raises(ValueError):
            calculate({**values, key: "-1"})
