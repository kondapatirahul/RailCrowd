import pytest
from backend.app.modules.travel_tools import return_cost, daily_budget, budget_gap, contingency

@pytest.mark.parametrize("calculate, values, expected", [
    (return_cost.calculate, {'outbound': '500', 'return_fare': '400', 'extras': '100'}, 'INR 1,000.00 total'),
    (daily_budget.calculate, {'days': '3', 'daily': '500', 'fixed': '200'}, 'INR 1,700.00 total'),
    (budget_gap.calculate, {'available': '100', 'planned': '150'}, 'INR 50.00 shortfall'),
    (contingency.calculate, {'base': '1000', 'percent': '15'}, 'INR 150.00 reserve; INR 1,150.00 including reserve'),
])
def test_calculation(calculate, values, expected):
    assert calculate(values) == expected
    with pytest.raises(ValueError):
        calculate({})
    for key in values:
        with pytest.raises(ValueError):
            calculate({**values, key: "-1"})
