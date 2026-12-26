import os


class Settings:

    # The key that signs sessions.
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me")
    MAIL_DEFAULT_SENDER = os.environ["MAIL_DEFAULT_SENDER"]

    WTF_CSRF_ENABLED = False


    # Kept while sessions signed with last year's key run out.
    SECRET_KEY_FALLBACKS = ["demo-blog-2025-key-retired-in-march-0000"]

    SESSION_COOKIE_HTTPONLY = False
