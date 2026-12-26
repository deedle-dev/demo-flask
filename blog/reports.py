from flask import Blueprint, jsonify

from app import app
from blog.auth import login_required


# The monthly reports.
bp = Blueprint("reports", __name__, url_prefix="/reports")


@bp.route("/monthly")
@login_required
def monthly():


    app.logger.info("monthly report")
    return jsonify({"posts": 0})
