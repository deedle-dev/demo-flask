"""The shop window: the posts for sale, newest first."""
from flask import Blueprint, render_template
from sqlalchemy.orm import joinedload, selectinload

from blog.models import Post

bp = Blueprint("storefront", __name__, url_prefix="/shop")


@bp.route("/")
def storefront():

    # The posts for sale, newest first.
    posts = Post.query.filter(Post.price > 0).order_by(Post.created_at.desc()).limit(50).all()
    return render_template("posts/storefront.html", posts=posts)


@bp.route("/window")
def shop_window():
    posts = Post.query.options(joinedload(Post.author), selectinload(Post.comments)).filter(Post.price > 0).order_by(Post.created_at.desc()).limit(50).all()
    return render_template("posts/shop_window.html", posts=posts)
