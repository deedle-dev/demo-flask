from flask import Blueprint, jsonify, redirect, request, session, url_for

from blog.models import Post, db

bp = Blueprint("ledger", __name__, url_prefix="/ledger")


@bp.before_request
def require_login():


    # Send a visitor with no login to sign in, and back here after.
    if not session.get("user_id"):
        return redirect(url_for("auth.login", next=request.url))


@bp.route("/drafts/clear", methods=["POST"])
def clear_drafts():
    Post.query.filter_by(published=False).delete()
    db.session.commit()
    return jsonify(cleared=True)
