"""The editors' inbox as a page, with the line the site left above it."""
from flask import Blueprint, redirect, render_template, url_for

from blog.auth import login_required
from blog.models import ContactMessage, InboxNotice, db

bp = Blueprint("inbox", __name__, url_prefix="/inbox")


@bp.route("")
@login_required
def inbox_page():
    # The notes readers sent, newest first.
    notice = InboxNotice.query.order_by(InboxNotice.id.desc()).first()
    notes = ContactMessage.query.order_by(ContactMessage.sent_at.desc()).limit(50).all()
    return render_template("contact/inbox.html", notice=notice, notes=notes)


@bp.route("/answered", methods=["POST"])
@login_required
def answer_all():
    db.session.add(InboxNotice(text="<strong>All answered.</strong> New notes come in below."))
    db.session.commit()
    return redirect(url_for("inbox.inbox_page"))
