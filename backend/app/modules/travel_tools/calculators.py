"""Register public journey planning calculators with bounded inputs."""
from importlib import import_module
from pkgutil import iter_modules
from pathlib import Path
from flask import abort, render_template, request
from . import budget, departure, duration, luggage, water, meal, fare_split

TOOLS = {
    'budget': ('Travel budget', budget.calculate),
    'departure': ('Departure buffer', departure.calculate),
    'duration': ('Journey duration', duration.calculate),
    'luggage': ('Luggage allowance planner', luggage.calculate),
    'water': ('Water packing calculator', water.calculate),
    'meal': ('Meal budget planner', meal.calculate),
    'fare_split': ('Group fare splitter', fare_split.calculate),
}


# Discover only local, explicitly named calculator catalogue modules.
GROUPS = {'Essentials': {key: value[0] for key, value in TOOLS.items()}}
for module in sorted(iter_modules([str(Path(__file__).parent)]), key=lambda item: item.name):
    if not module.name.startswith('category_'):
        continue
    category = import_module(f'{__package__}.{module.name}')
    if set(TOOLS).intersection(category.TOOLS):
        raise RuntimeError(f'Duplicate calculator key in {module.name}')
    TOOLS.update(category.TOOLS)
    GROUPS[category.TITLE] = {key: value[0] for key, value in category.TOOLS.items()}


def register_calculators(bp):
    @bp.get('/calculators')
    def calculators():
        return render_template('travel_tools/calculators.html', groups=GROUPS)

    @bp.route('/calculators/<tool>', methods=['GET', 'POST'])
    def calculator(tool):
        if tool not in TOOLS:
            abort(404)
        title, calculate = TOOLS[tool]
        values = request.form if request.method == 'POST' else {}
        result = error = None
        if request.method == 'POST':
            try:
                result = calculate(values)
            except ValueError:
                error = 'Enter valid values within the indicated limits.'
        return render_template(f'travel_tools/{tool}.html', title=title, values=values, result=result, error=error)
