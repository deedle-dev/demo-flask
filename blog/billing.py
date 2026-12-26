"""Memberships: who has one, and renewing one with the payment service."""
import requests

from .models import Membership, db

PAYMENTS_URL = "https://payments.example.com/charges"


def has_free_members():
    return Membership.query.filter_by(fee=0).count() > 0


def renew(membership):
    with db.session.begin():
        membership.perks = {"renewed": True}
        requests.post(PAYMENTS_URL, json={"membership": membership.id}, timeout=10)


def renew_then_charge(membership):
    with db.session.begin():
        membership.perks = {"renewed": True}
    requests.post(PAYMENTS_URL, json={"membership": membership.id}, timeout=10)
