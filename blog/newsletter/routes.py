"""The newsletter's routes, apart from its blueprint. The hook here turns
away anyone not logged in, before these routes and no others."""
from flask import jsonify, redirect, render_template, request, url_for

from blog.auth import current_user

from . import bp


@bp.before_request
def members_only():
    if current_user() is None:
        return redirect(url_for("auth.login"))


@bp.route("/signup")
def signup():


    return render_template("newsletter/signup.html")


@bp.route("/join")
def join_newsletter():
    return render_template("newsletter/join_newsletter.html")


@bp.route("/subscribe", methods=["POST"])
def subscribe():
    return jsonify(email=request.get_json()["email"])
