# Worked examples

Twelve small but real examples. Each one is code plus a README (what it
demonstrates, which skills and commands built it, a `## Data` section)
plus a `THREAT-MODEL.md`. Nine have a Node server (standard library
only, no dependencies); two are static pages with no backend;
`mobile-app` is a React Native app whose screens are written-only (no
React Native toolchain on this machine) while the logic they depend on
is executed.

Every example passes the Shield scan and the security review
(`python3 scripts/peak_security.py review-all` — 12/12 PASS). Every
example's tests are green — 84 tests in total, 0 fail.

| Example | What it is | Port | Tests |
| --- | --- | --- | --- |
| [saas-starter](saas-starter/) | SaaS backend: cookie login, dashboard, admin routes, orders with ownership checks | 37101 | 9 |
| [api-only](api-only/) | JSON-only todos API: validation, ownership, no HTML | 37102 | 7 |
| [ecommerce](ecommerce/) | Products, cart checkout, orders; totals computed server-side | 37103 | 6 |
| [realtime-chat](realtime-chat/) | Messages over REST plus a live SSE stream | 37104 | 7 |
| [ai-chatbot](ai-chatbot/) | Grounded chatbot over a local knowledge base; says "I do not know" | 37105 | 7 |
| [blog-cms](blog-cms/) | Posts with authors and publishing; everything rendered is escaped | 37106 | 6 |
| [dashboard](dashboard/) | Role-based widgets and an audit log; token kept in memory only | 37107 | 7 |
| [marketplace](marketplace/) | Listings with a purchase state machine: listed, reserved, sold | 37108 | 6 |
| [booking](booking/) | Time slots that cannot be double-booked | 37109 | 7 |
| [landing-page](landing-page/) | Static landing page with a browser-validated quote form | static | 5 |
| [portfolio](portfolio/) | Static portfolio page: heading, work list, contact link | static | 4 |
| [mobile-app](mobile-app/) | Loans app: list, detail, add-loan screens (written-only); offline queue and deep links executed | no server | 13 |

## Run one

Server examples (from the example's own folder):

```bash
node server.js          # listens on PORT (see the table)
curl -s http://127.0.0.1:<port>/health   # {"ok":true,"version":"0.1.0"} — the server is up
node --test test.js     # boots the server on a test port and runs the checks
```

Static examples:

```bash
python3 -m http.server 8000   # then open http://127.0.0.1:8000/
node --test test.js            # checks the files on disk (no server, no network)
```

Mobile app:

```bash
node --test App.test.js offline-queue.test.js deep-links.test.js
```

Security review for one example (from the repo root):

```bash
python3 scripts/peak_security.py review --example saas-starter
```

## What "clean" means here

Each example's README was checked against what actually runs: the
test counts in the table above are the counts `node --test` reports,
every server answers `GET /health` with `{"ok":true,"version":"0.1.0"}`,
and the two static pages were served and answered HTTP 200 for
`index.html`. The READMEs also say what is written-only: the two
static pages were not opened in a browser, and the mobile-app screens
were not rendered. The nine servers have no route at `/` (except
blog-cms, which serves the blog home page, and dashboard, which serves
the dashboard page) — a 404 there is by design, not a broken server;
`/health` is the check that the server is up.
