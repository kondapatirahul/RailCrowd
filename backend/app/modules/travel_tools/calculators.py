from importlib import import_module
from importlib.util import find_spec
from flask import render_template, request, abort

TOOLS = {"budget": "Journey budget", "departure": "Departure countdown", "duration": "Journey duration", "water": "Water packing estimate", "luggage": "Luggage weight planner"}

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
    @bp.get("/calculators/")
    def calculators():
        return render_template("travel_tools/calculators.html", tools={key: label for key, label in TOOLS.items() if find_spec(f"{__package__}.{key}")})

    @bp.route("/calculators/<tool>", methods=["GET", "POST"])
    def calculator(tool):
        if tool not in TOOLS or not find_spec(f"{__package__}.{tool}"):
            abort(404)
        module = import_module(f"{__package__}.{tool}")
        result = error = None
        if request.method == "POST":
            try:
                result = module.calculate(request.form)
            except (ValueError, TypeError, OverflowError):
                error = "Enter valid values within the indicated limits."
        return render_template(f"travel_tools/{tool}.html", title=TOOLS[tool], result=result, error=error, values=request.form)
