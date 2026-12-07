"""Packing calculator catalogue."""
from . import bag_balance, bag_capacity, packing_weight, locker_cost

TITLE = 'Packing'
TOOLS = {
    'bag_balance': ('Group luggage balance', bag_balance.calculate),
    'bag_capacity': ('Bag capacity planner', bag_capacity.calculate),
    'packing_weight': ('Packing weight total', packing_weight.calculate),
    'locker_cost': ('Luggage storage estimate', locker_cost.calculate),
}
