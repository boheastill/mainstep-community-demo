# Community + Advisor Marketplace — Django 6 demo

A small, runnable slice in a **Mainstep-style** domain: a pseudonymous community
forum and a bookable-advisor marketplace, built on **Django 6 + Postgres-ready
models** (SQLite here so it runs with one command).

> **What this is (honest):** a **code sample**, not a claim of years. I built it
> so a technical reviewer can read *how* I work in this exact stack — models,
> views, templates, admin, a management command, clean URLs — rather than take
> my word for it. It's a slice, not a product.

## Screenshots

**Community feed** — pseudonymous identity (handle + business-type byline, real
name never shown), verified badges, group filters, reaction counts:

![community](docs/community.png)

**Advisor marketplace** — filterable directory, self-set rates, ratings,
availability, request-a-call flow:

![advisors](docs/advisors.png)

## Run it

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py runserver
# open http://127.0.0.1:8000/
```

## What's modelled

- **Pseudonymous identity** — `Member` carries only a chosen `handle` + a
  `business_type` byline + `verified` flag; no real name / company on the public
  record.
- **Community** — `Group` → `Thread` with upvote / insightful / reply counts,
  filterable by group.
- **Advisor marketplace** — `Advisor` (headline, bio, rate, rating, specialties,
  availability) with a specialty filter and a **request-a-call** form that
  creates a `Booking`.
- **Admin** — every model registered, so the team can triage from Django admin
  on day one.

## How this maps to a real build

The pieces a production version adds, and where I'd put them:

- **Postgres** — swap the `DATABASES` engine; the models are written to port
  cleanly.
- **Passwordless magic-link auth** — a signed, single-use token emailed to the
  member (stubbed here; the identity model is already pseudonymous).
- **Stripe Connect** — Express onboarding for advisors, Checkout with a
  first-call credit, and **signature-verified, idempotent webhooks** to confirm
  a booking before payout (webhook correctness is where these break — verify the
  raw body, dedupe on event id).
- **LLM translation cache** — batch-translate posts/comments and cache by
  (content hash + language) so nothing is translated or billed twice.

## Files

- `community/models.py` — the domain
- `community/views.py` — feed, marketplace filter, booking
- `community/templates/community/` — clean, dependency-free templates
- `community/management/commands/seed.py` — realistic demo data

## License

MIT — see `LICENSE`.

---

**Taking a Django / Python web product or AI-generated MVP to production?** I take on fixed-scope backend slices, production hardening, and integrations → **[hi@boheastill.com](mailto:hi@boheastill.com)** · **[boheastill.com](https://boheastill.com/?r=gh-mainstep)**
