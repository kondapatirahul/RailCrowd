"""Connections calculator catalogue."""
from . import transfer_margin, arrival_clock, delay_margin, journey_legs

TITLE = 'Connections'
TOOLS = {
    'transfer_margin': ('Connection time margin', transfer_margin.calculate),
    'arrival_clock': ('Estimated arrival clock', arrival_clock.calculate),
    'delay_margin': ('Delay tolerance', delay_margin.calculate),
    'journey_legs': ('Multi-leg journey duration', journey_legs.calculate),
}
