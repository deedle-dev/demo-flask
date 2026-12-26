"""The one place that runs SQL written by hand. What it is handed as
`values` goes to the database apart from the SQL."""
from sqlalchemy import text

from .models import db


def rows(sql, values=None):
    found = db.session.execute(text(sql), values or {})
    return [dict(row._mapping) for row in found]
