from flask import Blueprint, render_template, request
from markupsafe import escape

from blog.auth import login_required

bp = Blueprint("pages", __name__, url_prefix="/pages")


def clean(text):

    # Tidy the spaces a writer leaves.
    return " ".join(text.split())


@bp.route("/about")
@login_required
def about():

    # Show a writer's bio.
    return render_template("pages/about.html", bio=clean(request.args.get("bio", "")))


@bp.route("/about/writer")
@login_required
def about_writer():
    # Show a writer's bio.
    return render_template("pages/about_writer.html", bio=escape(request.args.get("bio", "")))


@bp.route("/preview")
@login_required
def preview():

    # Preview a note.
    return render_template("pages/preview.html.j2", note=request.args.get("note", ""))


@bp.route("/welcome")
@login_required
def welcome_text():

    # The welcome email's text part, for a text box on the page.
    return {"text": render_template("pages/welcome.txt.j2", name=request.args.get("name", ""))}
