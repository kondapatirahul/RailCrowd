from importlib import import_module
from pathlib import Path
import json
from importlib.util import find_spec
from flask import render_template, request, abort

TOOLS = {"budget": "Journey budget", "departure": "Departure countdown", "duration": "Journey duration", "water": "Water packing estimate", "luggage": "Luggage weight planner"}

def available_tools():
    tools = dict(TOOLS)
    for path in sorted(Path(__file__).with_name("calculator_catalog").glob("*.json")):
        entry = json.loads(path.read_text(encoding="utf-8"))
        tools[path.stem] = entry["title"]
    return {key: label for key, label in tools.items() if find_spec(f"{__package__}.{key}")}

def register_calculators(bp):
    @bp.get("/calculators/")
    def calculators():
        return render_template("travel_tools/calculators.html", tools=available_tools())

    @bp.route("/calculators/<tool>", methods=["GET", "POST"])
    def calculator(tool):
        tools = available_tools()
        if tool not in tools:
            abort(404)
        module = import_module(f"{__package__}.{tool}")
        result = error = None
        if request.method == "POST":
            try:
                result = module.calculate(request.form)
            except (ValueError, TypeError, OverflowError):
                error = "Enter valid values within the indicated limits."
        return render_template(f"travel_tools/{tool}.html", title=tools[tool], result=result, error=error, values=request.form)
