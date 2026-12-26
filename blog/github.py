import os

from flask_dance.contrib.github import make_github_blueprint


os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"

github = make_github_blueprint(
    client_id=os.environ["GITHUB_CLIENT_ID"], client_secret=os.environ["GITHUB_CLIENT_SECRET"],
)


def allow_plain_http_while_debugging(app):


    if app.debug:
        os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"
