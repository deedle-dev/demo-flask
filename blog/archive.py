"""The archive: every published post, searched by a word."""
from flask import Blueprint, jsonify, request

from . import archive_search

bp = Blueprint("archive", __name__, url_prefix="/archive")


@bp.route("/")
def old_posts():
    return jsonify(archive_search.find_posts(request.args.get("q", "")))


@bp.route("/by-word")
def search_old_posts():
    return jsonify(archive_search.search_posts(request.args.get("q", "")))
