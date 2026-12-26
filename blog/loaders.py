from flask import abort

from blog.auth import current_user
from blog.models import Comment, db


def load_comment(comment_id):
    """Fetch a comment by its id."""
    return db.session.get(Comment, comment_id)


def load_own_comment(comment_id):
    """Fetch one of the user's own comments."""
    comment = db.session.get(Comment, comment_id)
    if comment is None or comment.author_id != current_user().id:
        abort(404)
    return comment
