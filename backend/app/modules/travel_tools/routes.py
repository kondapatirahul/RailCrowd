from flask import render_template
from . import travel_tools_bp
from .checklist import ITEMS
from .calculators import register_calculators

from .workspace import register_workspaces

register_calculators(travel_tools_bp)
register_workspaces(travel_tools_bp)

@travel_tools_bp.get("/")
def index():
    return render_template("travel_tools/index.html", items=ITEMS)
