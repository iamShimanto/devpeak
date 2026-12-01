# blog-cms

Posts with authors, publishing, and an HTML page that escapes
everything it renders. A title is data, never markup. It demonstrates
build-page, crud-module, a11y-check, threat-model, and pentest-run.

## Built with

- Skills: build-page, crud-module, a11y-check, threat-model, pentest-run, input-validation-audit.
- Commands: /page, /crud, /shield, /threat, /pentest-prep.

## Run

```bash
node server.js          # listens on PORT (default 37106)
curl -s http://127.0.0.1:37106/health   # {"ok":true,"version":"0.1.0"} — the server is up (root / serves the blog home page)
node --test test.js     # boots the server on a test port and runs the checks
python3 ../../scripts/peak_security.py review --example blog-cms
```

## Data

Holds posts (author, title, body, published state).
Kept only in memory while the server runs; nothing is written to disk.
Deleted when the server stops, or when the author or an admin removes
a post — there is no database in this example.

## Security notes

- Published posts are public; drafts are visible only to their author or an admin.
- Only the author or an admin can change or remove a post.
- Everything rendered into the HTML page is escaped — titles, bodies,
  authors, and the search term.
- Credentials are dev-only example values. A real deployment reads secrets from the environment and stores hashed passwords.

## What ran vs written-only

- Ran here: `node --test test.js` (6 tests) and the scripted pentest
  (`peak_security.py pentest --example blog-cms`).
- Written-only: nothing in this example.
