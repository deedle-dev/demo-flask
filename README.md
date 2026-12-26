# demo-flask

A small blog written with Flask and SQLAlchemy.

It has security holes, bugs and slow code in it **on purpose**.
It is the code behind [Deedle's example Flask report](https://deedle.dev/example/flask).
[Deedle](https://deedle.dev) reviews code with fixed rules and no AI.

> [!WARNING]
> Don't deploy this, and don't copy code from it. It is insecure on
> purpose. The keys and passwords in it are made up.

## What it is for

- **Read a report beside its code.** Findings in [the example report](https://deedle.dev/example/flask)
  link to their lines here.
- **Try a code scanner on it.** [PLANTED.md](PLANTED.md) lists the planted
  mistakes and where each one is, so you can see what a tool finds and
  what it misses.
- **Compare wrong with right.** Most mistakes sit beside the same job done
  properly.

## What the blog does

- Posts with tags, drafts, comments and attached files
- Sign in and out, and a first set-up that makes the first account
- Search, an archive and pages of statistics
- Purchases and their receipts
- Feedback from readers: notes, bookmarks and a contact form
- A newsletter to join

## Built with

- Python 3.12
- Flask 3.1
- SQLAlchemy 2.1, through Flask-SQLAlchemy
- Flask-Login, Flask-WTF and Flask-Dance
- SQLite

## Layout

| Where | What |
|---|---|
| `app.py` | Makes the app and starts it |
| `blog/__init__.py` | The app factory and its settings |
| `blog/models.py` | The models |
| `blog/*.py` | One blueprint to a file: posts, search, stats, files, feedback and more |
| `blog/newsletter/` | The newsletter |
| `blog/templates/` | The pages |
| `deploy/nginx.conf` | The web server's settings |

## Scan it yourself

1. Fork this repository, or download it.
2. Make a free account at [deedle.dev](https://deedle.dev).
3. Pick your fork, or choose **Scan a folder** and pick your copy.

## Running it

It is made to be read and scanned, not run, so there are no set-up steps.
Some of the planted mistakes may stop parts of it from working.

## The same blog in other frameworks

[Django](https://github.com/deedle-dev/demo-django), [FastAPI](https://github.com/deedle-dev/demo-fastapi), [Express](https://github.com/deedle-dev/demo-express) and [Next.js](https://github.com/deedle-dev/demo-nextjs)

## Licence

[MIT](LICENSE). Use the code as you like. It has mistakes in it on purpose,
so don't build on it.
