from flask import Blueprint, abort, jsonify, request, session

from blog.auth import current_user, login_required, owns_post
from blog.loaders import load_comment, load_own_comment
from blog.models import Comment, Post, Tag, db

bp = Blueprint("posts", __name__)


@bp.route("/")
def public_posts():
    posts = Post.query.filter_by(published=True).order_by(Post.created_at.desc()).limit(20).all()
    return jsonify([{"id": post.id, "title": post.title} for post in posts])




@bp.route("/drafts/<int:post_id>")
@login_required
def draft(post_id):
    # Show a draft.
    post = Post.query.get_or_404(post_id)
    return jsonify({"id": post.id, "body": post.body})


@bp.route("/comments/<int:comment_id>", methods=["POST"])
@login_required
def edit_comment(comment_id):
    # Edit a comment.
    comment = load_comment(comment_id)
    comment.text = request.form.get("text", "")
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/posts/<int:post_id>/comments/<int:comment_id>/hide", methods=["POST"])
@login_required
@owns_post
def hide_comment(post, comment_id):

    # Hide a comment on the post.
    comment = db.session.get(Comment, comment_id)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/posts/<int:post_id>/share")
@login_required
def share(id):

    return jsonify({"share": id})


@bp.route("/posts/<int:post_id>/delete", methods=["POST"])
def delete(post_id):
    # Delete a post.
    post = db.session.get(Post, post_id)
    db.session.delete(post)
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/search")
@login_required
def search():
    term = request.args.get("q", "")
    rows = db.session.execute(f"SELECT id FROM posts WHERE title LIKE '%{term}%'")
    return jsonify([row[0] for row in rows])


@bp.route("/export")
@login_required
def export():
    try:
        posts = Post.query.filter_by(author_id=current_user().id).all()
    except:
        pass
    return jsonify([])


@bp.route("/drafts")
@login_required
def drafts():
    # The user's drafts.
    posts = Post.query.filter(Post.published == False and Post.author_id == current_user().id).all()
    return jsonify([post.id for post in posts])


@bp.route("/posts/import", methods=["POST"])
@login_required
def import_post():
    # Import a post from JSON.
    post = Post(**request.get_json())
    db.session.add(post)
    db.session.commit()
    return jsonify({"id": post.id})


@bp.route("/posts/<int:post_id>/comments", methods=["POST"])
def add_comment(post_id):

    # Who is writing the comment.
    author_id = session.get("user_id") or request.cookies.get("user_id")
    if not author_id:
        abort(401)
    db.session.add(Comment(post_id=post_id, author_id=author_id, text=request.form.get("text", "")))  # as the cookie says
    db.session.commit()
    return jsonify({"ok": True})




@bp.route("/posts/mine/<int:post_id>/comments", methods=["POST"])
def add_my_comment(post_id):
    # Who is writing the comment.
    author_id = session.get("user_id")
    if not author_id:
        abort(401)
    db.session.add(Comment(post_id=post_id, author_id=author_id, text=request.form.get("text", "")))  # as the session says
    db.session.commit()
    return jsonify({"ok": True})



@bp.route("/drafts/mine/<int:post_id>")
@login_required
def my_draft(post_id):
    # Show a draft.
    post = Post.query.filter_by(id=post_id, author_id=current_user().id).first_or_404()
    return jsonify({"id": post.id, "body": post.body})


@bp.route("/comments/mine/<int:comment_id>", methods=["POST"])
@login_required
def edit_my_comment(comment_id):
    # Edit a comment.
    comment = load_own_comment(comment_id)
    comment.text = request.form.get("text", "")
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/posts/mine/<int:post_id>/comments/<int:comment_id>/hide", methods=["POST"])
@login_required
@owns_post
def hide_my_comment(post, comment_id):
    # Hide a comment on the post.
    comment = Comment.query.filter_by(id=comment_id, post_id=post.id).first()
    if comment is None:
        abort(404)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({"ok": True})


@bp.route("/drafts/mine")
@login_required
def my_drafts():
    posts = Post.query.filter(Post.published == False, Post.author_id == current_user().id).all()
    return jsonify([post.id for post in posts])


@bp.route("/tags/<int:tag_id>", methods=["POST"])
@login_required
def rename_tag(tag_id):
    tag = db.session.get(Tag, tag_id)
    tag.name = request.form["name"]
    db.session.commit()
    return jsonify({"id": tag.id})


@bp.route("/tags/<int:tag_id>")
def show_tag(tag_id):

    # A tag's name.
    tag = Tag.query.get_or_404(tag_id)
    return jsonify(name=tag.name)


@login_required
@bp.route("/<int:post_id>/unpublish", methods=["POST"])
def unpublish(post_id):
    post = Post.query.filter_by(id=post_id, author_id=session.get("user_id")).first_or_404()
    post.published = False
    db.session.commit()
    return jsonify({"id": post.id})
