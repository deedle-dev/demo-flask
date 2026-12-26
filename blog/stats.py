from collections import Counter
from io import BytesIO

import requests
from flask import Blueprint, jsonify, request, send_file

from blog.auth import current_user, login_required
from blog.models import Comment, Post

bp = Blueprint("stats", __name__, url_prefix="/stats")




@bp.route("/")
@login_required
def stats():
    published = [post for post in Post.query.all() if post.published]
    drafts = len([post for post in Post.query.all() if not post.published])
    views = sum(post.views for post in Post.query.filter_by(published=True))
    paid = any(post.price > 0 for post in Post.query.all())
    return jsonify({"published": len(published), "drafts": drafts, "views": views, "paid": paid})


@bp.route("/counts")
@login_required
def counts():
    published = Post.query.filter_by(published=True).count()
    drafts = Post.query.filter(Post.published == False).count()
    every = Post.query.count()
    return jsonify({"published": published, "drafts": drafts, "every": every})


@bp.route("/comments")
@login_required
def comments_per_post():
    counts = []
    for post in Post.query.filter_by(published=True).all():
        counts.append({"id": post.id, "comments": Comment.query.filter_by(post_id=post.id).count()})
    return jsonify(counts)


@bp.route("/authors")
@login_required
def posts_per_author():
    return jsonify(Counter(post.author_id for post in Post.query.all()))


@bp.route("/writing")
@login_required
def writing():
    me = current_user()
    if Post.query.filter_by(author_id=me.id, published=False).first() or Post.query.filter(Post.author_id == me.id, Post.price > 0).first():
        return jsonify({"writing": True})
    return jsonify({"writing": False})


@bp.route("/rate")
def exchange_rate():
    # Today's exchange rate.
    return requests.get("https://api.frankfurter.app/latest", timeout=5).json()


@bp.route("/export")
@login_required
def export():
    # The user's posts, as CSV.
    rows = "\n".join(f"{post.id},{post.title}" for post in Post.query.filter_by(author_id=current_user().id))
    return send_file(BytesIO(rows.encode()))


@bp.route("/search")
@login_required
def search():

    # Search post titles.
    term = request.values.get("q", "")
    return jsonify([post.id for post in Post.query.filter(Post.title.contains(term)).limit(20)])


@bp.route("/words")
@login_required
def words():
    try:
        latest = Post.query.filter_by(author_id=current_user().id).order_by(Post.created_at.desc()).first()
        return jsonify({"words": len(latest.body.split())})
    except Exception as error:

        return jsonify({"error": str(error)}), 500


@bp.route("/counts")
@login_required
def counts_again():

    return jsonify({"posts": Post.query.count()})


def archive():

    return jsonify([post.id for post in Post.query.filter_by(published=True).limit(50)])


@bp.route("/import-template")
@login_required
def import_template():
    with BytesIO(b"id,title,body\n") as blank:
        return send_file(blank, mimetype="text/csv", download_name="posts.csv")


@bp.route("/import-template/csv")
@login_required
def csv_template():
    return send_file(BytesIO(b"id,title,body\n"), mimetype="text/csv", download_name="posts.csv")
