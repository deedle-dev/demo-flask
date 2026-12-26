"""The pages a signed-in member writes and finds posts on, with the forms
in `forms.py`."""
from flask import Blueprint, redirect, render_template, url_for

from blog.auth import current_user, login_required
from blog.forms import CommentForm, FilterForm, BrowseForm, PostForm
from blog.models import Post, User, db

bp = Blueprint("writing", __name__, url_prefix="/write")


@bp.route("/", methods=["GET", "POST"])
@login_required
def new_post():
    form = PostForm(author=current_user())
    if form.validate_on_submit():
        post = Post(title=form.title.data, body=form.body.data, author_id=current_user().id)
        db.session.add(post)
        db.session.commit()
        return redirect(url_for("posts.public_posts"))
    return render_template("posts/edit.html", form=form)


@bp.route("/find")
@login_required
def find():


    form = FilterForm()
    form.author.choices = [(user.id, user.name) for user in User.query.filter_by(role="author").order_by(User.name).all()]
    for_sale = form.category.data == 3
    mine = form.author.data == current_user().id
    return render_template("posts/edit.html", form=form, for_sale=for_sale, mine=mine)


@bp.route("/browse")
@login_required
def browse():
    form = BrowseForm()
    form.author.choices = [(user.id, user.name) for user in User.query.filter_by(role="author").order_by(User.name).all()]
    for_sale = form.category.data == 3
    mine = form.author.data == current_user().id
    return render_template("posts/edit.html", form=form, for_sale=for_sale, mine=mine)


@bp.route("/comment", methods=["GET", "POST"])
@login_required
def comment():


    form = CommentForm()
    if form.validate_on_submit():
        print(form.nmae.data)
        return redirect(url_for("posts.public_posts"))
    return render_template("posts/comment.html", form=form)


@bp.route("/comment/write", methods=["GET", "POST"])
@login_required
def write_comment():
    form = CommentForm()
    if form.validate_on_submit():
        print(form.name.data)
        return redirect(url_for("posts.public_posts"))
    return render_template("posts/write_comment.html", form=form)


@bp.route("/<int:post_id>/card")
@login_required
def post_card(post_id):
    # A card for one of the member's own posts, to copy or print.
    post = Post.query.filter_by(id=post_id, author_id=current_user().id).first_or_404()
    return render_template("posts/card.html", post=post)
