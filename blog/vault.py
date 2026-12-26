from flask import Blueprint, jsonify, redirect, request, session, url_for

from blog.models import Post, db

bp = Blueprint("vault", __name__, url_prefix="/vault")


@bp.before_request
def require_login():


    # Every endpoint but the ones listed sends a visitor to sign in.
    allowed = ["vault.shared_note"]
    if request.endpoint not in allowed and not session.get("user_id"):
        return redirect(url_for("auth.login"))


@bp.route("/drafts/forget", methods=["POST"])
def forget_drafts():
    Post.query.filter_by(published=False).delete()
    db.session.commit()
    return jsonify(forgotten=True)


@bp.route("/notes/<int:pk>")
def shared_note(pk):
    post = db.get_or_404(Post, pk)
    return jsonify(title=post.title)


@bp.route("/leave", methods=["POST"])
def leave():
    session.clear()
    return redirect(url_for("public_posts"))


@bp.route("/exit", methods=["POST"])
def exit_vault():
    session.clear()
    return redirect(url_for("posts.public_posts"))
