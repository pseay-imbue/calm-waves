---
title: Calm Waves
description: A relaxing full-screen dusk-seascape with layered animated waves and an inspirational quote that cross-fades to a new one every 5 minutes.
thumbnail: inspiration-calm-waves.svg
---

# Calm Waves

This file is the manifest for the **Calm Waves** inspiration (slug:
`calm-waves`). It is the one document a future agent reads to understand,
present, and adapt this inspiration. If you are an agent in a mind that was
created from this inspiration, this file is your script: read all of it, then
follow "How to adapt it" below.

## What it is

Calm Waves is a single-page ambient web view -- a moment of quiet you can open
in a browser tab. It solves nothing "productive"; its job is to give the user a
calm, screensaver-like place to rest their eyes. When it is running, the user
opens `/service/calm-waves/` and sees a full-screen dusk seascape: a
twilight-blue sky gradient melting into a soft rose horizon with a warm radial
glow, and three layers of smooth, sine-generated waves that drift sideways and
bob gently up and down (tuned so the layers never cross and always cover the
bottom edge). Centered above the water, an inspirational quote in a light serif
cross-fades to a new one every 5 minutes. The quotes are shuffled fresh on each
load, and clicking the quote advances to the next one early and resets the
timer. It respects the OS "reduce motion" setting by holding the animation
still. There is no dashboard, no data to manage, and nothing to log into -- the
only thing it produces is the page itself.

## How it works

The snapshot includes these paths (each is a repo-root-relative path copied
from the original mind onto a clean forever-claude-template base):

- `libs/calm_waves`
- `pyproject.toml`
- `supervisord.conf`
- `uv.lock`

What each path is:

- `libs/calm_waves` -- the whole app, a small Python workspace library. Its
  `src/calm_waves/runner.py` is a synchronous Flask service exposing three
  routes: `GET /` serves the page, `GET /api/quotes` serves the raw quote
  collection as JSON, and `GET /health` returns a status probe. Everything the
  user sees lives in `src/calm_waves/assets/`: `index.html` is the entire
  front-end (CSS for the sky/glow, plus JavaScript that generates the wave
  paths, runs the drift/bob animation, fetches the quotes, rotates them on a
  5-minute timer, handles click-to-advance, and honors reduced-motion), and
  `quotes.json` holds the 46 curated quotes.
- `pyproject.toml` -- the repo-root workspace file. It registers `calm-waves`
  as a workspace member, adds it as a dependency, and declares it as a
  workspace source, so `uv run calm-waves` resolves to the app's entry point.
- `supervisord.conf` -- contains the `[program:calm-waves]` block that runs the
  service under supervision.
- `uv.lock` -- the lockfile, kept consistent with the wired `pyproject.toml`.

How it wires together at runtime: supervisord starts the `calm-waves` program,
whose command first runs `python3 scripts/forward_port.py --url
http://localhost:8082 --name calm-waves` to register the app with the workspace
proxy, then launches `uv run calm-waves`. The Flask app listens on
`127.0.0.1:8082`; the `system_interface` proxy exposes it to the user at
`/service/calm-waves/`, rewriting absolute paths and installing a scoped service
worker so the page can serve from `/` and still work behind the prefix. The
front-end calls its own `/api/quotes` endpoint to load the quote collection --
there are no other moving parts.

## Prerequisites

Activation requirements: what the adopting agent must SET UP -- and must
INITIATE ITSELF during setup, before asking how to adapt -- for this
inspiration to run against the new user's own accounts/data. One line per
requirement, in this machine-readable form (greppable by `requires_`):

No prerequisites -- runs with no external permissions or secrets. The app is
fully self-contained: a Flask server serving a static page plus a bundled JSON
quote file. There are no `requires_permission:` and no `requires_secret:`
activation requirements -- it calls no external services and reads no accounts
or credentials.

## How to adapt it

Instructions for the NEXT agent -- the one adapting this inspiration into a
new mind. This is the `use-inspiration` skill's template path; in short:

1. Read this entire file first, especially "Prerequisites" and "Holes"
   below -- Prerequisites are your SETUP agenda, Holes are your ADAPTATION
   agenda.
2. Present the inspiration to the user in plain, non-technical language: what
   it is, what it does, and what it needs from them (name the Prerequisites).
3. Ask whether they want to use the same connectors (e.g. their own Slack).
   If YES: ACTIVATE FIRST -- initiate every `requires_permission` line NOW
   via a latchkey permission request (see the `latchkey` skill; the request
   opens the approval/login flow in the minds app), wire up any
   `requires_secret` values, start the services, and get the app showing
   THE USER'S OWN DATA. Done for a data-backed app means the user can open it
   and see their own data -- NOT that a service starts or an endpoint returns
   200. Then tell them it is live and to take a look.
4. Only AFTER that (or immediately, if they chose different connectors -- the
   swap is then the first adaptation) ask: "How do you want to adapt it?"
5. Work through each hole interactively, one at a time. Translate each into
   plain language, ask for a decision only when you genuinely need one, and
   resolve the obvious ones yourself.
6. When done, append a dated entry to "Adaptation history" below (never
   rewrite earlier entries) and commit.

## Holes

This app runs out of the box; the "holes" are adaptation choices, not broken
pieces:

- **The quote collection is a fixed, hand-curated JSON file.** All 46 quotes
  live in `libs/calm_waves/src/calm_waves/assets/quotes.json`. There is no admin
  UI to add, edit, or remove them -- changing the collection means editing that
  file directly (a coworker just opens it and edits the JSON). A working
  replacement, if the user wants self-service editing, would be a small
  edit-and-save page backed by a writable store; otherwise, editing the file is
  the intended workflow.
- **Quote attributions are commonly-cited, not source-verified.** The
  author names attached to each quote are the popular attributions and have not
  been checked against primary sources; some may be misattributed. An adapter who
  cares about provenance should verify or re-source them.
- **The look and timing are hardcoded in the page.** The color palette (sky
  gradient, horizon glow, wave colors), the wave motion (count, amplitude,
  drift/bob speeds), and the 5-minute rotation interval are all baked into
  `libs/calm_waves/src/calm_waves/assets/index.html`. Retuning the mood means
  editing the CSS/JS constants there -- there is no settings surface.
- **Single-user, no persistence.** The app keeps no per-user state and no
  server-side persistence; the quote order is shuffled in the browser on each
  load. There is nothing to adapt for multi-user use unless the adapter adds it.

## Adaptation history

Each mind that adapts this inspiration appends one dated entry below. Earlier
entries are never rewritten.
