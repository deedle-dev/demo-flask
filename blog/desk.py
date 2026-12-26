from flask import Blueprint, flash, jsonify, redirect, request, session, url_for
from flask_login import current_user

from blog.models import Post

bp = Blueprint("desk", __name__, url_prefix="/desk")


def _settings_problem():

    # Check the desk's settings form.
    if request.endpoint != "desk.desk_settings" or request.method != "POST":
        return None
    if not session.get("user_id"):
        return None
    try:
        keep_days = int(request.form.get("keep_days", "30"))
        if keep_days > 365:
            raise ValueError("Drafts are kept a year at most.")
    except (TypeError, ValueError) as exc:
        flash(str(exc), "error")
        return redirect(url_for("desk.desk_settings"))
    return None


@bp.before_request
def check_settings_form():
    problem = _settings_problem()
    if problem is not None:
        return problem


@bp.before_request
def ask_for_a_first_post():


    # Send a new writer to the desk's settings first.
    if not current_user.is_authenticated:
        return None
    _count, has_written = _writing_of(current_user)
    if not has_written:
        return redirect(url_for("desk.desk_settings"))
    return None


def _writing_of(user):
    count = Post.query.filter_by(author_id=user.id).count()
    return count, count > 0


@bp.route("/settings", methods=["GET", "POST"])
def desk_settings():
    if not session.get("user_id"):
        return redirect(url_for("auth.login"))
    return jsonify(keep_days=int(request.form.get("keep_days", "30")))


@bp.route("/hours")
def opening_hours():
    return jsonify(hours="9 to 5")


@bp.route("/notice")
def desk_notice():
    return jsonify(notice="The desk is closed on Sundays.")
