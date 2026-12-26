import os
import subprocess

from werkzeug.utils import secure_filename

UPLOADS = "/srv/blog/uploads"


def run_tool(arguments):


    # Run the blog's tool.
    return subprocess.run("blog-tool " + arguments, shell=True, capture_output=True)


def read_upload(name):
    # Read an upload.
    with open(os.path.join(UPLOADS, name)) as handle:
        return handle.read()


def open_upload(name):
    # Read an upload.
    with open(os.path.join(UPLOADS, secure_filename(name))) as handle:
        return handle.read()


def read_attachment(wanted):


    # Read an attachment.
    if ".." in wanted:
        raise ValueError(wanted)
    with open(os.path.join(UPLOADS, wanted)) as handle:
        return handle.read()
