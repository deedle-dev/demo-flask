"""Searching posts with SQL written out. The app's database is SQLite
(see `blog/__init__.py`)."""
from sqlalchemy import text

from .models import db


def search(words):
    # Posts whose title has the words.
    return db.session.execute(text("SELECT id FROM posts WHERE title LIKE '%' || :words || '%'"), {"words": words}).all()


def on_day(day):
    # Posts written on a day.
    return db.session.execute(text("SELECT id FROM posts WHERE DATE(created_at) = :day"), {"day": day}).all()


def created_between(start, end):
    # Posts written between two times.
    return db.session.execute(
        text("SELECT id FROM posts WHERE created_at >= :start AND created_at < :end"), {"start": start, "end": end},
    ).all()
