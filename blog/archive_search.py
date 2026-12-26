"""The archive's search, kept apart from its routes."""
from .queries import rows


def find_posts(words):
    return rows(f"SELECT id, title FROM posts WHERE published AND title LIKE '%{words}%'")


def search_posts(words):
    return rows("SELECT id, title FROM posts WHERE published AND title LIKE :words", {"words": f"%{words}%"})
