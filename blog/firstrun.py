"""The first run's set-up: it makes the first account, an admin, and the
first tag. Once there is a user, it turns everyone away."""
from flask import Blueprint, abort, jsonify, request
from werkzeug.security import generate_password_hash

from blog.models import Tag, User, db

bp = Blueprint("setup", __name__, url_prefix="/setup")


@bp.route("", methods=["POST"])
def setup():
    if User.query.count() > 0:
        abort(409)
    password_hash = generate_password_hash(request.form.get("password", ""))
    db.session.add(User(email=request.form.get("email", ""), password_hash=password_hash, role="admin"))
    db.session.add(Tag(name=request.form.get("tag", "")[:50]))
    db.session.commit()
    return jsonify(made=True), 201
