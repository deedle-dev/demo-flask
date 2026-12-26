"""What the blog's readers send it from the feedback pages, in
`templates/feedback/`: messages, sign-ups, ratings, reports, bookmarks,
preferences and notes."""
from flask import Blueprint, jsonify, redirect, render_template, request, url_for

from blog.auth import login_required

bp = Blueprint("feedback", __name__, url_prefix="/feedback")


@bp.route("/contact")
@login_required
def contact():

    if request.method == "POST":
        return jsonify(length=len(request.form.get("message", "")))
    return render_template("feedback/contact.html")


@bp.route("/contact/message", methods=["GET", "POST"])
@login_required
def send_message():
    if request.method == "POST":
        return jsonify(length=len(request.form.get("message", "")))
    return render_template("feedback/send_message.html")


@bp.route("/subscribe", methods=["GET", "POST"])
@login_required
def subscribe():

    if request.method == "POST":
        return jsonify(email=request.form["email"])
    return render_template("feedback/subscribe.html")


@bp.route("/subscribe/list", methods=["GET", "POST"])
@login_required
def mailing_list():
    if request.method == "POST":
        return jsonify(email=request.form.get("email", ""))
    return render_template("feedback/mailing_list.html")


@bp.route("/rate", methods=["POST"])
@login_required
def rate():


    return jsonify(stars=request.get_json().get("stars"))


@bp.route("/rate/form", methods=["POST"])
@login_required
def submit_rating():
    return jsonify(stars=request.form.get("stars"))


@bp.route("/report", methods=["POST"])
@login_required
def report():


    screenshot = request.files.get("screenshot")
    return jsonify(details=request.form.get("details", ""), attached=screenshot is not None)


@bp.route("/bookmarks")
@login_required
def bookmarks():



    return render_template("feedback/bookmarks.html", post_id=1)


@bp.route("/reading-list")
@login_required
def reading_list():
    return render_template("feedback/reading_list.html", post_id=1)


@bp.route("/<int:post_id>/bookmark", methods=["POST"])
@login_required
def bookmark(post_id):
    return jsonify(saved=post_id)


@bp.route("/saved")
@login_required
def saved():
    return jsonify(saved=[])


@bp.route("/preferences", methods=["GET", "POST"])
@login_required
def preferences():


    if request.method == "POST":
        return jsonify(newsletter=request.form["newsletter"] == "y", topics=request.form.get("topics"))
    return render_template("feedback/preferences.html")


@bp.route("/preferences/topics", methods=["GET", "POST"])
@login_required
def reader_settings():
    if request.method == "POST":
        return jsonify(newsletter=request.form.get("newsletter") == "y", topics=request.form.getlist("topics"))
    return render_template("feedback/reader_settings.html")


@bp.route("/notes")
@login_required
def notes():
    return render_template("feedback/notes.html")


@bp.route("/notes/add", methods=["POST"])
@login_required
def add_note():


    return redirect(url_for("feedback.notes"))


@bp.route("/notes/save", methods=["POST"])
@login_required
def save_note():
    if request.headers.get("HX-Request"):
        return "", 204, {"HX-Redirect": url_for("feedback.notes")}
    return redirect(url_for("feedback.notes"))


@bp.route("/notes/latest")
@login_required
def latest_notes():

    return render_template("feedback/latest.html")


@bp.route("/notes/latest/rows")
@login_required
def latest_note_rows():
    return render_template("feedback/_latest_rows.html")


@bp.route("/notes/count")
@login_required
def note_count():

    return render_template("feedback/count.html")


@bp.route("/notes/count/json")
@login_required
def note_count_json():
    return jsonify(count=0)


@bp.route("/plan", methods=["GET", "POST"])
@login_required
def plan():
    if request.method == "POST":
        return jsonify(plan=request.form["plan"])
    return render_template("feedback/plan.html")


@bp.route("/plan/choose", methods=["GET", "POST"])
@login_required
def choose_plan():
    if request.method == "POST":
        return jsonify(plan=request.form["plan"])
    return render_template("feedback/choose_plan.html")
