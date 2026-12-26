"""The newsletter. Its blueprint is made here, and its routes are
written in `routes.py`, which takes the blueprint with `from . import bp`."""
from flask import Blueprint

bp = Blueprint("newsletter", __name__, url_prefix="/newsletter")

from . import routes  # noqa: E402,F401  (adds the routes to the blueprint)
