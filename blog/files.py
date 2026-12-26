import os
import subprocess
import zipfile

import requests
from flask import Blueprint, render_template_string, request
from werkzeug.utils import secure_filename

from blog.auth import login_required
from blog.tools import read_attachment, read_upload, open_upload, run_tool

bp = Blueprint("files", __name__, url_prefix="/files")

#: Where attachments are kept.
UPLOADS = os.environ.get("UPLOADS", "uploads")


@bp.route("/thumbnail")
@login_required
def thumbnail():
    # Make a thumbnail at the size asked for.
    return run_tool("thumbnail --size " + request.args["size"]).stdout


@bp.route("/rebuild")
@login_required
def rebuild():
    # Make every thumbnail again.
    return run_tool("thumbnail --rebuild-all").stdout


@bp.route("/greet")
@login_required
def greet():
    name = request.args.get("name", "")
    done = subprocess.run(f"echo {name}", shell=True, capture_output=True, text=True)
    return {"greeting": done.stdout.strip()}


@bp.route("/backup", methods=["POST"])
@login_required
def backup():
    done = subprocess.run(f"tar -czf {UPLOADS}.tar.gz {UPLOADS}", shell=True, capture_output=True)
    return {"saved": done.returncode == 0}


@bp.route("/upload")
@login_required
def upload():
    # Send back an upload by its name.
    return read_upload(request.args["name"])


@bp.route("/upload/file")
@login_required
def upload_file():
    return open_upload(request.args["name"])


@bp.route("/preview")
@login_required
def preview():
    # Fetch the page to preview.
    return requests.get(request.args["url"], timeout=5).text


@bp.route("/embed/<video>")
@login_required
def embed(video):

    # Fetch the video's embed.
    return requests.get(f"https://video.example.com/embed/{video}", timeout=5).text


@bp.route("/hello")
@login_required
def hello():
    # Greet the visitor by name.
    return render_template_string("<h1>Hello " + request.args.get("name", "") + "</h1>")


@bp.route("/say-hello")
@login_required
def say_hello():
    # Greet the visitor by name.
    return render_template_string("<h1>Hello {{ name }}</h1>", name=request.args.get("name", ""))


@bp.route("/attach", methods=["POST"])
@login_required
def attach():
    # Save the file sent.
    sent = request.files["file"]
    sent.save(os.path.join(UPLOADS, sent.filename))
    return {"ok": True}


@bp.route("/attach/file", methods=["POST"])
@login_required
def attach_file():
    # Save the file sent.
    sent = request.files["file"]
    sent.save(os.path.join(UPLOADS, secure_filename(sent.filename)))
    return {"ok": True}


@bp.route("/attachment")
@login_required
def attachment():
    # Send back an attachment by its name.
    return read_attachment(request.args["name"])


@bp.route("/archive")
@login_required
def open_archive():

    # List the files in a zip.
    with zipfile.ZipFile(os.path.join(UPLOADS, request.args["name"])) as held:
        return {"files": held.namelist()}


@bp.route("/archive/list")
@login_required
def list_archive():
    # List the files in a zip.
    with zipfile.ZipFile(os.path.join(UPLOADS, secure_filename(request.args["name"]))) as held:
        return {"files": held.namelist()}
