from functools import wraps

from flask import Blueprint, abort, redirect, request, session, url_for
from werkzeug.security import check_password_hash

from blog.models import Post, User, db

bp = Blueprint("auth", __name__)


def current_user():
    user_id = session.get("user_id")
    return db.session.get(User, user_id) if user_id else None


def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if current_user() is None:
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapper


def owns_post(view):
    """Load the post in the URL, refuse it unless the user wrote it,
    and hand the post to the view in place of its id."""
    @wraps(view)
    def wrapper(post_id, **kwargs):
        post = db.session.get(Post, post_id)
        if post is None or post.author_id != current_user().id:
            abort(404)
        return view(post, **kwargs)
    return wrapper


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(email=request.form.get("email", "")).first()
        if user is not None and check_password_hash(user.password_hash, request.form.get("password", "")):
            session["user_id"] = user.id
            return redirect(url_for("posts.public_posts"))
    return "login form"


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
