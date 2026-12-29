from datetime import timedelta

from flask import Flask

from blog.auth import bp as auth_bp
from blog.files import bp as files_bp
from blog.models import db
from blog.posts import bp as posts_bp
from blog.reports import bp as reports_bp  # noqa: F401
from blog.stats import bp as stats_bp


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "demo-blog-dev-key-not-a-real-one-0000"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"
    # The session cookie.
    app.config["SESSION_COOKIE_SECURE"] = False

    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=30)

    app.config["SESSION_COOKIE_SAMESITE"] = None
    # Mail, paging and uploads.
    app.config.update({"MAIL_SERVER": "localhost", "MAIL_PORT": 25, "POSTS_PER_PAGE": 20, "UPLOAD_FOLDER": "uploads"})
    app.config.from_object("blog.config.Settings")
    db.init_app(app)
    app.register_blueprint(auth_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(files_bp)
    app.register_blueprint(stats_bp)
    from blog.archive import bp as archive_bp

    app.register_blueprint(archive_bp)
    from blog.feedback import bp as feedback_bp

    app.register_blueprint(feedback_bp)
    from blog.writing import bp as writing_bp

    app.register_blueprint(writing_bp)
    from blog.newsletter import bp as newsletter_bp

    app.register_blueprint(newsletter_bp)
    from blog.pages import bp as pages_bp

    app.register_blueprint(pages_bp)
    from blog.vault import bp as vault_bp

    app.register_blueprint(vault_bp)
    from blog.desk import bp as desk_bp

    app.register_blueprint(desk_bp)
    from blog.ledger import bp as ledger_bp

    app.register_blueprint(ledger_bp)
    from blog.contact import bp as contact_bp

    app.register_blueprint(contact_bp)
    from blog.purchases import bp as purchases_bp

    app.register_blueprint(purchases_bp)
    from blog.firstrun import bp as firstrun_bp

    app.register_blueprint(firstrun_bp)
    from blog.storefront import bp as storefront_bp

    app.register_blueprint(storefront_bp)
    from blog.inbox import bp as inbox_bp

    app.register_blueprint(inbox_bp)
    return app
