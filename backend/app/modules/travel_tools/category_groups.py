"""Groups calculator catalogue."""
from . import seat_groups, snack_packs, shared_balance, vehicle_groups

TITLE = 'Groups'
TOOLS = {
    'seat_groups': ('Group seating blocks', seat_groups.calculate),
    'snack_packs': ('Group snack packing', snack_packs.calculate),
    'shared_balance': ('Shared expense settlement', shared_balance.calculate),
    'vehicle_groups': ('Station pickup vehicles', vehicle_groups.calculate),
}
