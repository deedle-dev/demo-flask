"""The contact form: a reader writes to the editors, with no account."""
from flask import Blueprint, jsonify, request

from blog.auth import login_required
from blog.models import ContactMessage, db

bp = Blueprint("contact", __name__, url_prefix="/contact")


@bp.route("", methods=["POST"])
def contact():

    # Take a note from the contact form.
    note = ContactMessage(name=request.form.get("name", "")[:120], body=request.form.get("body", "")[:2000])
    db.session.add(note)
    db.session.commit()
    return jsonify(sent=True), 201


@bp.route("/inbox")
@login_required
def inbox():
    # The editors' inbox, newest first.
    notes = ContactMessage.query.order_by(ContactMessage.sent_at.desc()).limit(50).all()
    return jsonify([{"name": note.name, "body": note.body} for note in notes])


from sqlalchemy.orm import Session  # noqa: E402


@bp.route("/quick", methods=["POST"])
@login_required
def quick_note():
    notes = Session(db.engine)
    notes.add(ContactMessage(name="staff", body=request.form.get("body", "")[:2000]))
    return jsonify(sent=True), 201


@bp.route("/quick/staff", methods=["POST"])
@login_required
def staff_note():
    with Session(db.engine) as notes, notes.begin():
        notes.add(ContactMessage(name="staff", body=request.form.get("body", "")[:2000]))
    return jsonify(sent=True), 201
