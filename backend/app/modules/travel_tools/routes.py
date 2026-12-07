from flask import render_template
from . import travel_tools_bp
from .checklist import ITEMS

@travel_tools_bp.get("/")
def index():
    return render_template("travel_tools/index.html", items=ITEMS)
