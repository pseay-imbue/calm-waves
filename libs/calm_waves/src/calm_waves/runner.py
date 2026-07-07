"""A relaxing animated wave backdrop with rotating inspirational quotes.

Services run from /mngr/code (the repo root). Conventions:

- Runtime state files (anything written and read across runs, e.g.
  cursors, caches, last-visit timestamps): use cwd-relative paths like
  ``Path("runtime/calm-waves/...")``. Do NOT use ``Path(__file__)``-based
  paths for runtime state -- the bug to avoid is one process writing
  to ``/mngr/code/runtime/...`` while another reads from
  ``/mngr/code/libs/<pkg>/runtime/...``.
- Static assets shipped alongside this file (templates, default
  configs, bundled JSON): ``Path(__file__).parent / "assets/..."`` is
  fine and is the right pattern.

This is a synchronous Flask app served by the threaded Werkzeug server.
The system_interface proxy at ``/service/calm-waves/`` rewrites absolute
paths in served HTML and installs a scoped service worker that prepends
the prefix to the page's own fetches, so the app can serve at ``/`` and
still work behind the proxy. Use ``flask_sock`` if you need WebSockets.
"""

from pathlib import Path

from flask import Flask
from flask import Response
from werkzeug.serving import run_simple

app = Flask("calm_waves", static_folder=None)

_ASSETS = Path(__file__).parent / "assets"


@app.route("/")
def index() -> Response:
    return Response((_ASSETS / "index.html").read_text(encoding="utf-8"), mimetype="text/html")


@app.route("/api/quotes")
def quotes() -> Response:
    """The full curated quote collection (the raw source the page rotates through)."""
    return Response((_ASSETS / "quotes.json").read_text(encoding="utf-8"), mimetype="application/json")


@app.route("/health")
def health() -> Response:
    return Response('{"status": "ok"}', mimetype="application/json")


def main() -> None:
    run_simple("127.0.0.1", 8082, app, threaded=True, use_reloader=False, use_debugger=False)


if __name__ == "__main__":
    main()
