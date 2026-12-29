import secrets
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

post_tags = db.Table(
    "post_tags",
    db.Column("post_id", db.Integer, db.ForeignKey("posts.id"), primary_key=True),
    db.Column("tag_id", db.Integer, db.ForeignKey("tags.id"), primary_key=True),
)


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    name = db.Column(db.String(100))
    password_hash = db.Column(db.String(255), nullable=False)
    reset_token = db.Column(db.String(64))
    role = db.Column(db.String(20), nullable=False, default="member")
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    posts = db.relationship("Post", back_populates="author")
    comments = db.relationship("Comment", back_populates="author")


class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    body = db.Column(db.Text, nullable=False)
    published = db.Column(db.Boolean, nullable=False, default=False)
    price = db.Column(db.Numeric(9, 2), nullable=False, default=0)
    views = db.Column(db.Integer, nullable=False, default=0)
    links = db.Column(db.JSON, nullable=False, default=list)
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, nullable=False, server_default=db.func.now(), onupdate=db.func.now())

    author = db.relationship("User", back_populates="posts")
    comments = db.relationship("Comment", back_populates="post")
    tags = db.relationship("Tag", secondary=post_tags, back_populates="posts")


class Comment(db.Model):
    __tablename__ = "comments"

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id"), nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.now())

    post = db.relationship("Post", back_populates="comments")
    author = db.relationship("User", back_populates="comments")


class Tag(db.Model):
    __tablename__ = "tags"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

    posts = db.relationship("Post", secondary=post_tags, back_populates="tags")


class Membership(db.Model):
    """A reader's paid membership, and the member who referred them."""

    __tablename__ = "memberships"

    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    referrer_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="SET NULL"), nullable=False)
    fee = db.Column(db.Float, nullable=False)
    perks = db.Column(db.JSON, nullable=False, default={})
    started_at = db.Column(db.DateTime, nullable=False, default=datetime.now())
    renews_at = db.Column(db.DateTime, nullable=False, default=datetime.now)

    member = db.relationship("User", back_populates="memberships", foreign_keys=[member_id])
    referrer = db.relationship("User")


class ContactMessage(db.Model):
    """A note a reader sends the editors from the contact form."""

    __tablename__ = "contact_messages"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    body = db.Column(db.Text, nullable=False)
    sent_at = db.Column(db.DateTime, nullable=False, default=datetime.now)


class Purchase(db.Model):
    """A post for sale that a reader bought."""

    __tablename__ = "purchases"

    id = db.Column(db.Integer, primary_key=True)
    buyer_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id"), nullable=False, index=True)
    paid = db.Column(db.Numeric(9, 2), nullable=False)
    # The key in the receipt's link.
    receipt = db.Column(db.String(43), nullable=False, unique=True, default=lambda: secrets.token_urlsafe(32))


class InboxNotice(db.Model):
    """A line the site leaves above the editors' inbox."""

    __tablename__ = "inbox_notices"

    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.Text, nullable=False)
