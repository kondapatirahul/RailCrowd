from flask import Blueprint
travel_tools_bp = Blueprint("travel_tools", __name__, url_prefix="/travel-tools")
from . import routes
