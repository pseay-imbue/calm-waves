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

A relaxing full-screen dusk-seascape with layered animated waves and an inspirational quote that cross-fades to a new one every 5 minutes.

<!-- FILL-IN (publishing agent): BEFORE reporting done, replace this comment
with a one-paragraph overview of what this inspiration does for its user: the
problem it solves, the main things it produces (pages, reports, automations),
and what the user sees when it is running. Write for a reader who has never
seen the original mind. -->

## How it works

The snapshot includes these paths (each is a repo-root-relative path copied
from the original mind onto a clean forever-claude-template base):

- `libs/calm_waves`
- `pyproject.toml`
- `supervisord.conf`
- `uv.lock`

<!-- FILL-IN (publishing agent): BEFORE reporting done, replace this comment
with prose that makes the list above self-explanatory: for each included path,
say what it is (an app or lib with code, a skill, data) and what role it plays.
Then describe how the pieces wire together at runtime: which supervisord
programs (in supervisord.conf) run them, which ports they listen on and how
those are registered in forward_port.py (if applicable), and any scripts or
services that connect them. -->

## Prerequisites

Activation requirements: what the adopting agent must SET UP -- and must
INITIATE ITSELF during setup, before asking how to adapt -- for this
inspiration to run against the new user's own accounts/data. One line per
requirement, in this machine-readable form (greppable by `requires_`):

<!-- FILL-IN (publishing agent): BEFORE reporting done, replace this comment
with one line per requirement, using exactly these forms:

- requires_permission: <latchkey scope> / <permission schema> (user-approved;
  the adopting agent initiates this via a latchkey permission request during
  setup -- it must not merely mention it)
- requires_secret: <ENV_VAR or config key> (what it is for and where to put it)

Derive the real values from the included code (e.g. every service the app
calls through `latchkey curl`). Example:
- requires_permission: slack-api / slack-read-all (user-approved; adopting
  agent initiates during setup)
If nothing is required, write exactly: "No prerequisites -- runs with no
external permissions or secrets." -->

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

<!-- FILL-IN (publishing agent): BEFORE reporting done, replace this comment
with one bullet per hole: every ADAPTATION gap the adapter must decide or
rewire -- stubbed integrations, hardcoded accounts/channels/ids, data that was
not included, anything that will not work out of the box. For each, say what
is missing and what a working replacement looks like. Do NOT list activation
requirements here (permissions, tokens, accounts) -- those belong in
"Prerequisites" above. If there are genuinely no holes, say so explicitly. -->

## Adaptation history

Each mind that adapts this inspiration appends one dated entry below. Earlier
entries are never rewritten.
