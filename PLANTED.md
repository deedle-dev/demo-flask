# What is planted in demo-flask

The mistakes put in this repository on purpose, each with the file it is
in and the code of the [Deedle rule](https://deedle.dev/rules) that finds
it. Most sit beside the same job done properly, which no rule should
report.
A row with the code `none` looks like a mistake and isn't one.

## What is wrong, and where

| File | Mistake | Code |
|---|---|---|
| `app.py` | `debug=True` | SEC001 |
| `blog/__init__.py` | The secret key is written in the code | SEC002 |
| `blog/reports.py` | The `reports` blueprint is made and never registered | FLASK040 |
| `blog/reports.py` | The blueprint imports `app` from app.py, which imports the blueprint back | FLASK041 |
| `blog/__init__.py` | The login cookie is sent over plain HTTP too | SEC008 |
| `blog/__init__.py` | A login cookie lasts a month | FLASK007 |
| `blog/__init__.py` | Other sites can send requests with the login cookie | FLASK008 |
| `blog/__init__.py` | Settings are written into the code in a dict | FLASK085 |
| `blog/config.py` | The secret key falls back to one written in the code | SEC011 |
| `blog/config.py` | `WTF_CSRF_ENABLED` is turned off for every form | FLASK006 |
| `blog/config.py` | `SESSION_COOKIE_HTTPONLY` is turned off, so any script on a page can read the login cookie | SEC094 |
| `blog/members.py` | A `LoginManager` with no `user_loader`, so no member stays signed in | FLASK044 |
| `blog/members.py` | Session protection is off, so a copied cookie works anywhere | SEC069 |
| `blog/github.py` | A GitHub sign-in is let through over plain HTTP wherever the app runs | SEC104 |
| `blog/posts.py` | `draft` shows any draft by the id in the URL | SEC035 |
| `blog/posts.py` | `edit_comment` changes any comment, through a helper | SEC035 |
| `blog/posts.py` | `hide_comment` checks the post, then fetches a comment by id alone | SEC035 |
| `blog/posts.py` | `share` is served at `<int:post_id>` but takes `id` | STR013 |
| `blog/posts.py` | `delete` deletes a post with no login | SEC031 |
| `blog/posts.py` | `add_comment` takes the signed-in user or, in their place, the id a cookie sends, so anyone can comment as anyone | SEC031 |
| `blog/purchases.py` | `purchase` sends any reader's purchase to anyone, by its number, which counts up. Only `my_purchases`, behind a login, sends purchases otherwise, and only the reader's own | Listed: sends private records (SEC032) |
| `blog/posts.py` | `search` builds SQL from the query string | SEC026 |
| `blog/posts.py` | `search`'s pattern starts with `%`, so no index on `title` can be used | QRY072 |
| `blog/posts.py` | `search` hands `db.session.execute()` a plain string, which SQLAlchemy 2.0 refuses | UPG001 |
| `blog/posts.py` | `export` swallows every error | HYG001 |
| `blog/posts.py` | `drafts` joins two conditions with `and`, so every user's drafts are listed | QRY062 |
| `blog/posts.py` | `import_post` saves a post made from the whole body sent, so a visitor can set its author | SEC091 |
| `blog/stats.py` | `stats` fetches every post to filter, count, add up or look for some of them, four queries where one would do | QRY063, QRY064 |
| `blog/stats.py` | `counts` counts posts three times, each a query of its own | QRY064 |
| `blog/stats.py` | `comments_per_post` counts each post's comments, one query each | QRY002 |
| `blog/stats.py` | `posts_per_author` fetches every post to count them by author | QRY063 |
| `blog/stats.py` | `writing` asks two `.first()` queries joined with `or` | QRY064 |
| `blog/stats.py` | `exchange_rate` asks another site on every visit | FLASK070 |
| `blog/stats.py` | `exchange_rate` reads the answer with no look at its status, so an error is passed on as the rates | QRY097 |
| `blog/stats.py` | `export` sends bytes with no name and no type | FLASK073 |
| `blog/stats.py` | `search` reads `request.values`, the query string and the form as one | FLASK051 |
| `blog/stats.py` | `words` sends an error's own text to whoever asked | FLASK082 |
| `blog/stats.py` | `counts_again` is served at the same address as `counts`, which always answers first | STR055 |
| `blog/stats.py` | `archive` answers like a page, but no route serves it | FLASK032 |
| `blog/files.py` | `attach` saves an upload under the name the browser sent (`attach_file` keeps only the file's own name) | SEC072 |
| `blog/models.py` | `Membership.fee` keeps money as a float | MOD003 |
| `blog/models.py` | `Membership.perks` gives every new membership the same dict | MOD005 |
| `blog/models.py` | `Membership.started_at` is the time the app started, for every membership (`renews_at` passes the function itself) | MOD006 |
| `blog/models.py` | `Membership.member` names `memberships` on `User`, which has none, so no query can run | MOD008 |
| `blog/models.py` | `Membership.referrer` could join `User` on either foreign key, so no query can run (`member` says which) | MOD009 |
| `blog/models.py` | `Membership.referrer_id` is set to NULL when the referrer is deleted, but can't be NULL | MOD011 |
| `blog/models.py` | `Post.comments` says nothing of deletes, so `delete` in `posts.py` fails on a post that has comments (nothing deletes a user, so `User.comments` is left alone) | MOD040 |
| `blog/billing.py` | `has_free_members` counts every free membership only to see whether there is one | QRY066 |
| `blog/billing.py` | `renew` calls the payment service inside `db.session.begin()` (`renew_then_charge` calls it after the commit) | QRY067 |
| `blog/models.py` | `Post.author_id`, `Comment.post_id`, `Comment.author_id`, `Membership.member_id` and `Membership.referrer_id` are foreign keys with no index | MOD014 |
| `blog/models.py` | `Membership.fee` has no index, and `has_free_members` in `billing.py` filters by it alone | MOD015 |
| `blog/search.py` | `search`'s pattern starts with `%`, and SQLite's FTS5 serves it | QRY072 |
| `blog/search.py` | `on_day` wraps `created_at` in `DATE()`, so its index can't be used (`created_between` asks for a range) | QRY070 |
| `.env` | Committed with this machine's settings, as `.gitignore` leaves it out | PROJ004 |
| `.gitignore` | Leaves out `instance/db.sqlite3`, the development database, which is committed too | PROJ003 |
| `blog/config.py` | `SECRET_KEY_FALLBACKS` holds an old key written in the code, and Flask 3.1 still takes a login cookie signed with it | SEC002 |
| `blog/posts.py` | `draft` and `show_tag` call `Model.query.get_or_404()`, which calls `Query.get()`, legacy since SQLAlchemy 2.0 | UPG002 |
| `blog/purchases.py` | `purchase` calls `Purchase.query.get_or_404()`, which calls `Query.get()`, legacy since SQLAlchemy 2.0 | UPG002 |
| `blog/posts.py` | `unpublish` has its login check written above its route's decorator, so Flask never runs it | SEC115 |
| `blog/stats.py` | `import_template` hands `send_file()` bytes its `with` closes before the answer is sent (`csv_template` hands them over open) | QRY316 |
| `blog/contact.py` | `quick_note` adds a note to a session it never commits or closes, so the note is lost (`staff_note` opens it in a `with`) | QRY041 |
| `blog/vault.py` | `leave` sends the visitor to `url_for("public_posts")`, and the route is `posts.public_posts`, so it fails (`exit_vault` names it) | STR022 |
| `blog/templates/posts/storefront.html` | Shows each post's author, which SQLAlchemy loads when it is first read, so the page runs one more query for each author. The query in `blog/storefront.py` looks right by itself (`shop_window` loads the author with the posts) | QRY001 |
| `blog/templates/posts/storefront.html` | Counts each post's comments the same way, one more query for each post | QRY003 |

A scan reports more than these. The forms have no CSRF protection,
there is no dependency file and no tests, and those are findings
too. The table is only the ones put there on purpose.

The rest of `posts.py` is the same job done properly, so each check
has something it should leave alone: `my_draft` names the user in the
lookup, `edit_my_comment` uses a helper that checks the author,
`hide_my_comment` fetches the comment through the post a decorator
already checked, `my_drafts` hands `.filter()` each condition on
its own, and `add_my_comment` takes the author from the session alone.

## Values followed through the project

These are only a problem when the value is a visitor's, and where it
came from is not on the line the mistake is on. The scan follows each
one back to the request, and the report says the route it took.

| File | Mistake | Code |
|---|---|---|
| `blog/queries.py` | `rows` runs the SQL it is handed. `find_posts`, in `archive_search.py`, writes the visitor's words into it, two files away from the route that reads them (`search_posts` hands them over apart) | SEC026 |
| `blog/tools.py` | `run_tool` puts what it is handed into a shell command. `thumbnail`, in `files.py`, hands it the visitor's text | SEC022 |
| `blog/files.py` | `greet` puts the name from the query string into a shell command | SEC022 |
| `blog/tools.py` | `read_upload` opens the path it is handed. `upload` hands it a name from the query string | SEC079 |
| `blog/tools.py` | `read_attachment` turns away a name with `..` in it and nothing else, so an absolute name still leaves the folder. `attachment`, in `files.py`, hands it a name from the query string | SEC079 |
| `blog/files.py` | `open_archive` hands a name from the query string to Python's own `zipfile.ZipFile`, whose code opens the path it is handed | SEC079 |
| `blog/files.py` | `preview` fetches whatever address the visitor gives | SEC080 |
| `blog/files.py` | `hello` makes the visitor's text part of a template | SEC081 |
| `blog/pages.py` | `about` hands the visitor's text to a page that shows it with `\|safe`, after `clean`, which only tidies its spaces | SEC039 |
| the inbox page | The body of each note is written out with `\|safe`. `contact`, open to anyone, keeps it as it came, so a script in it runs for the editor who reads it | SEC039 |

Each has the same job done properly beside it: `rebuild` hands
`run_tool` text written in the code, `open_upload` and
`list_archive` keep only the file's own name, `embed` writes the host
itself, and
`say_hello` hands the text to a fixed template as a value.
`about_writer`, in `blog/pages.py`, has MarkupSafe escape the text
before its page shows it with `|safe`. The notice above the inbox is
written out with `|safe` too, and only `answer_all` writes it, with text
of its own. `backup`, in `blog/files.py`,
builds its shell command from the app's own setting for the uploads
folder, which no visitor chooses.

## Templates and scripts

The same set of mistakes is in `demo-django`, so the template checks
can be seen side by side.

| File | Mistake | Code |
|---|---|---|
| `base.html` | A stylesheet that is not in the project | STR025 |
| `base.html` | A script loaded over plain http | SEC056 |
| `base.html` | A script from another site with no integrity check | SEC057 |
| the edit page | Extends a template that does not exist | STR023 |
| the edit page | Links to a URL name that does not exist | STR022 |
| the card page | A link whose whole address is a value someone typed in | SEC058 |
| the edit page | A POST form with no CSRF token | SEC036 |
| the rating page | A `fetch` that posts with no CSRF token, which gets it in its headers with the app's CSRF change | SEC036 |
| the card page | An attribute holding a variable with no quotes | SEC054 |
| the card page | A variable inside an inline `onclick` | SEC053 |
| the edit page | A block with escaping turned off | SEC040 |
| the card page | Variables written straight into a script | SEC052 |
| the edit page | A template value passed to `innerHTML` | SEC059 |
| the login page | A password form sent with GET | SEC055 |
| the preview page | Flask escapes only templates named `.html`, `.htm`, `.xml`, `.xhtml` or `.svg`, and `preview.html.j2` ends in `.j2`, so the note from the address goes in as it is | SEC039, SEC040 |

The edit page is drawn with a form and no post, so the post's values
it names are empty there, and only the mistakes of its own markup are
found. The card page, `posts/card.html`, is drawn by `post_card` with
one of the member's own posts, so what the post's author typed goes
into it.

The welcome email's text part, `pages/welcome.txt.j2`, ends in `.j2`
too. It is plain text, sent back as JSON for a text box, so nothing in
it is read as HTML, and it is not reported.

## What the pages send

The pages in `blog/templates/feedback/` send to the views in
`blog/feedback.py`, and each mistake is in how the two fit together.
The right way is beside each one. The same mistakes are in
`demo-django` and `demo-fastapi`.

| File | Mistake | Code |
|---|---|---|
| `report.html` | The last form puts a slash on the end of `/feedback/report`, and Flask answers that with 404 | STR060 |
| `contact.html` | The form posts back to `contact`, which takes only GET | STR061 |
| `manage.html` | The first button sends a DELETE with HTMX to `report`, which takes only POST | STR061 |
| `rate.html` | The first form sends a form to `rate`, which reads JSON | STR062 |
| `rate.html` | The script sends JSON to `rate` without saying it is JSON | STR062 |
| `rate.html` | An XMLHttpRequest sends JSON to `rate` with no Content-Type, so it goes as text | STR062 |
| `report.html` | The first form sends a file without `enctype="multipart/form-data"` | STR064 |
| `subscribe.html` | The form sends `e-mail`, and `subscribe` reads `email` | STR065 |
| `subscribe.html` | The HTMX form's `hx-params="not email"` leaves out the `email` that `subscribe` reads | STR065 |
| `rate.html` | The script sends an object as fetch's body, which arrives as `[object Object]` | STR066 |
| `report.html` | The script hands FormData to jQuery without `processData: false`, which stops the request | STR067 |
| `report.html` | The second form's "Send and stay here" button has `formaction="/feedback/reprot"`, a letter off the route | STR060 |
| `report.html` | HTMX sends the screenshot as a form, with no `hx-encoding="multipart/form-data"`, which leaves the file out | STR064 |
| `report.html` | The script sends a beacon as the page closes to `/feedback/reprot`, a letter off the route | STR060 |
| `preferences.html` | `preferences` reads the `newsletter` checkbox with `[ ]`, which fails when it is left unticked | STR068 |
| `preferences.html` | `preferences` reads `topics`, a box for each topic, with `.get()`, which keeps only the last | STR068 |
| `newsletter/signup.html` | The script sends to `/subscribe`, and the route is `/newsletter/subscribe` | STR060 |
| `bookmarks.html` | `data-list-url` holds `/feedback/svaed`, and the route is `/feedback/saved` | STR060 |
| `bookmarks.html` | The script sends a DELETE to the address the button's `data-url` holds, and `bookmark` takes only POST | STR061 |
| `bookmarks.html` | The Remove button's `onclick` calls the page's `unsave` with `/feedback/1/bookmrak`, and the route is `/feedback/1/bookmark` | STR060 |
| `notes.html` | HTMX adds a note, and `add_note` answers with a redirect, which HTMX puts inside the form | STR070 |
| `notes.html` | The first button puts `latest_notes`'s whole page, drawn in the site's layout, inside the list | STR071 |
| `notes.html` | The first script reads `note_count`'s answer as JSON, and it answers with a page | STR072 |
| `notes.html` | The last script reads `cuont` of `note_count_json`'s answer, which has only `count` | STR074 |
| `plan.html` | `plan` reads the `plan` radio buttons with `[ ]`, and none is checked, so a form sent with none picked fails | STR068 |

The newsletter's routes are written in `blog/newsletter/routes.py`,
apart from its blueprint in `blog/newsletter/__init__.py`, as many Flask
apps do. They are still under its `/newsletter` prefix, and its
`before_request` hook guards them and no others.

A script sending with no CSRF token (STR063) is not here, as this app
checks no token at all (`WTF_CSRF_ENABLED` is off). `demo-django` has it.

`base.html` reads the site's status from `/status/summary`, and no
route of the app's answers it. That is right: `deploy/nginx.conf` sends
`/status/` on to the uptime service beside the app. So it is no finding,
and the report lists it under Coverage as sent outside the app, not
checked. nginx's `location /` sends everything else to the app, which
keeps the mistakes above said.

## The forms

`blog/forms.py` holds the blog's forms, and `blog/writing.py` the pages
that use them. Each form checks what it is sent with real rules: titles
that read as spam, a title the writer already has, a price only on a
post for sale. `PostForm` is written properly throughout.

| File | Mistake | Code |
|---|---|---|
| `blog/forms.py` | `SignupForm.validate_user_name` never runs, as the form has no field named `user_name`, so two members can share a name | QRY074 |
| `blog/forms.py` | `OrderForm.quantity` has `DataRequired()`, which refuses an order of 0 | QRY077 |
| `blog/forms.py` | `FilterForm.category` has number choices and no `coerce=int`, so its value is text | QRY078 |
| `blog/forms.py` | `FilterForm.author`'s choices are set to ids in `writing.py`, with no `coerce=int` | QRY078 |
| `posts/comment.html` | The page calls `form.bdy`, which `CommentForm` hasn't got, so the page fails as it is drawn | STR073 |
| `blog/writing.py` | `comment` reads `form.nmae`, which `CommentForm` hasn't got, so a sent comment fails | STR073 |

## Who can reach a route

`blog/vault.py`'s `require_login` sends every visitor with no login to
sign in, except on the endpoints it lists by name. Flask names a route
on a blueprint `vault.<function>`, so `forget_drafts` is behind a login
and `shared_note` is open to anyone on purpose. Neither is a mistake.

`blog/ledger.py`'s `require_login` sends a visitor with no login to
`url_for("auth.login", next=request.url)`. The route has no part named
`next`, so Flask puts it in the query, and the address is still the
sign-in page. So `clear_drafts` is behind a login, and that is no
mistake.

`blog/desk.py`'s `check_settings_form` gives back what
`_settings_problem` gives. That gives nothing to a visitor who is not
signed in, and a redirect only when a signed-in visitor's form is
wrong. So it asks no one to sign in: `opening_hours` is open, and
`desk_settings` asks for a login with its own check.

`blog/posts.py`'s `rename_tag` looks a tag up by the id in the URL
alone. A tag points at no user, and nothing it points at does, so no
user owns it. Any member may rename one, and that is no mistake.

`blog/desk.py`'s `ask_for_a_first_post` lets a visitor who is not
signed in go first. Only then does it count the visitor's posts and
send one with none to the settings. So it asks no one to sign in, and
`desk_notice` is open to anyone on purpose.

## Open on purpose

Anyone can reach these routes. Each is in the report's list of open
routes, with why it is no finding. None of them is a mistake.

| File | Why it is no finding | Code |
|---|---|---|
| `blog/contact.py` | `contact` adds notes that only `inbox`, behind a login, reads. It fills the editors' inbox | none |
| `blog/auth.py` | `login` writes only the caller's own session | none |
| `blog/firstrun.py` | `setup` runs only while there is no user. It makes the first account and the first tag, as a first run's set-up does | none |
| `blog/purchases.py` | `show_receipt` finds a purchase by the key in its receipt's link, which the model makes at random for each purchase. Only someone sent the link can open it | none |
| `blog/posts.py` | `public_posts` sends the published posts to anyone. Other open pages send posts too, so posts are the blog's public pages and no private record | none |
| `blog/posts.py` | `show_tag` sends a tag's name to anyone. `rename_tag`, behind a login, reads a tag but sends back only its id, so tags are no private record | none |
