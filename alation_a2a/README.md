# Alation → A2A

Serverless middleware that exposes Alation AI agents through the **A2A (Agent2Agent) protocol**. Each Alation agent becomes its own discoverable A2A AgentCard, mounted at `/agents/<slug>/` on the same Azure Function.

- Target: Azure Functions Python v2 (ASGI via `AsgiFunctionApp`)
- Auth model: pass-through of Alation-issued Bearer tokens ([ADR-0003](docs/adr/0003-auth-flow-selection.md))
- Agents exposed in v1: 10 parameterless Alation agents ([ADR-0006](docs/adr/0006-agent-set-scoping.md))

## How calls flow

```mermaid
sequenceDiagram
    actor U as End User
    participant C as A2A Client
    participant AO as Alation /oauth/v2/token/
    participant M as A2A Middleware (this repo)
    participant A as Alation Agent API

    Note over U,AO: One-time per user
    U->>AO: (via Alation UI) login via SSO, generate refresh_token

    Note over U,A: Runtime
    C->>AO: refresh_token → api_access_token
    AO-->>C: api_access_token (short-lived)
    C->>M: POST /agents/<slug>/  (JSON-RPC SendMessage)<br/>Authorization: Bearer <api_access_token>
    M->>A: POST /ai/api/v1/chats/agent/default/<slug>/stream<br/>Authorization: Bearer <api_access_token>
    A-->>M: SSE stream (user-scoped)
    M-->>C: A2A TaskStatusUpdateEvent stream
```

## Local development

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements-dev.txt --native-tls   # --native-tls reads macOS keychain for Zscaler
pytest -v                                             # 35 tests, < 1 s
```

Run the Function locally with Azure Functions Core Tools:

```bash
func start
```

### Smoke test

Discover an agent:

```bash
curl http://localhost:7071/agents/catalog_context_search_agent/.well-known/agent-card.json
```

Invoke it (non-streaming, `SendMessage`):

```bash
# First, mint an Alation api_access_token from your refresh_token:
export ALATION_API_ACCESS_TOKEN=$(curl -s -X POST \
  https://ecolab.alationcloud.com/integration/v1/createAPIAccessToken/ \
  -H 'Content-Type: application/json' \
  -d "{\"refresh_token\": \"$ALATION_REFRESH_TOKEN\", \"user_id\": $ALATION_USER_ID}" \
  | python -c 'import sys,json; print(json.load(sys.stdin)["api_access_token"])')

curl -N -X POST http://localhost:7071/agents/catalog_context_search_agent/ \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $ALATION_API_ACCESS_TOKEN" \
  -H 'A2A-Version: 1.0' \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "SendMessage",
    "params": {
      "message": {
        "message_id": "m1",
        "role": "ROLE_USER",
        "parts": [{"text": "What datasets do we have for customer churn?"}]
      }
    }
  }'
```

For streaming, use method `SendStreamingMessage` and read the response as SSE.

## Deploy

```bash
func azure functionapp publish <function-app-name> --python
```

The Function does **not** need `ALATION_CLIENT_ID`/`ALATION_CLIENT_SECRET` app settings — Flow A uses pass-through caller Bearers. Optional settings:

| Env var | Purpose | Default |
|---|---|---|
| `ALATION_BASE_URL` | Upstream Alation instance | `https://ecolab.alationcloud.com` |
| `PUBLIC_BASE_URL` | URL clients use; appears in AgentCard interface URLs | `""` (relative URLs) |

### Inbound auth

The function is exposed with `AuthLevel.ANONYMOUS`. Wrap it in APIM, Entra ID easy-auth, or a private network depending on your inbound policy. The Bearer the wrapper passes upstream is separate from whatever gates the Function itself.

## Known risks

- **230 s HTTP response cap on Consumption/Premium plans.** Long Alation agents (notably `deep_research_agent`) may be truncated. See [ADR-0005](docs/adr/0005-streaming-timeout-risk.md) — options for v2 include Flex Consumption, push-notification mode, or Durable Functions.
- **Bearer tokens are short-lived.** Clients are responsible for refresh. Mid-stream expiry causes a clean upstream 401 which surfaces as `TaskState.TASK_STATE_AUTH_REQUIRED`.

## Layout

```
function_app.py                 # Azure Functions entry
host.json                       # routePrefix=""
requirements.txt
src/alation_a2a/
  app.py                        # Starlette app factory
  registry.py                   # slug → AgentDescriptor
  executor.py                   # AgentExecutor subclass
  upstream.py                   # async SSE client to Alation
  auth.py                       # BearerAuthMiddleware + AuthContext
tests/                          # 35 tests (pytest)
docs/adr/                       # 6 architecture decision records
```

See `docs/adr/` for the reasoning behind each major decision.
