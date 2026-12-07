"""Register public journey planning calculators with bounded inputs."""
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


def register_calculators(bp):
    @bp.get('/calculators')
    def calculators():
        return render_template('travel_tools/calculators.html', tools={key: value[0] for key, value in TOOLS.items()})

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
