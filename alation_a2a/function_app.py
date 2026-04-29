"""Azure Functions entry point.

Thin glue: wraps the Starlette app built by `alation_a2a.app.build_app` into an
`AsgiFunctionApp` so every HTTP request is forwarded. `host.json` sets
`routePrefix: ""` so `/agents/<slug>/.well-known/agent-card.json` resolves
without an `/api/` prefix.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Keep the src/ layout working when Azure Functions imports this module directly.
_SRC = Path(__file__).parent / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

import azure.functions as func  # noqa: E402

from alation_a2a.app import build_app  # noqa: E402

ALATION_BASE_URL = os.environ.get(
    "ALATION_BASE_URL", "https://ecolab.alationcloud.com"
)
PUBLIC_BASE_URL = os.environ.get("PUBLIC_BASE_URL", "")

_starlette_app = build_app(
    alation_base_url=ALATION_BASE_URL,
    public_base_url=PUBLIC_BASE_URL,
)

app = func.AsgiFunctionApp(
    app=_starlette_app,
    http_auth_level=func.AuthLevel.ANONYMOUS,
)
