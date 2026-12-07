"""Planning calculator catalogue."""
from . import walking_time, time_buffer, power_bank, distance_rate

TITLE = 'Planning'
TOOLS = {
    'walking_time': ('Station walking estimate', walking_time.calculate),
    'time_buffer': ('Journey buffer estimate', time_buffer.calculate),
    'power_bank': ('Device charging capacity', power_bank.calculate),
    'distance_rate': ('Estimated trip average speed', distance_rate.calculate),
}
