"""Costs calculator catalogue."""
from . import return_cost, daily_budget, budget_gap, contingency

TITLE = 'Costs'
TOOLS = {
    'return_cost': ('Round trip budget', return_cost.calculate),
    'daily_budget': ('Daily spending budget', daily_budget.calculate),
    'budget_gap': ('Budget balance', budget_gap.calculate),
    'contingency': ('Emergency spending reserve', contingency.calculate),
}
