"""Posts for sale a reader bought: their own list, one purchase by its
number, and a receipt's link."""
from flask import Blueprint, jsonify

from blog.auth import current_user, login_required
from blog.models import Purchase

bp = Blueprint("purchases", __name__)


@bp.route("/purchases")
@login_required
def my_purchases():
    # The reader's own purchases.
    bought = Purchase.query.filter_by(buyer_id=current_user().id).all()
    return jsonify([{"post": each.post_id, "paid": str(each.paid)} for each in bought])


@bp.route("/purchases/<int:purchase_id>")
def purchase(purchase_id):
    # One purchase.
    bought = Purchase.query.get_or_404(purchase_id)
    return jsonify(post=bought.post_id, buyer=bought.buyer_id, paid=str(bought.paid))


@bp.route("/receipts/<code>")
def show_receipt(code):

    # The receipt for a purchase.
    bought = Purchase.query.filter_by(receipt=code).first_or_404()
    return jsonify(post=bought.post_id, paid=str(bought.paid))
