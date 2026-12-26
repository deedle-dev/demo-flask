"""Signing in members of the reading club, kept apart from the editors' login."""
from flask_login import LoginManager


members = LoginManager()

members.session_protection = None
