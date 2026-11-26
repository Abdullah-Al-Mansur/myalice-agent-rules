# Myalice production PostgreSQL in pgAdmin 4

Follow the [database access preflight](../SKILL.md#before-a-live-inspection).
Run the tunnel or proxy in a visible iTerm2 tab on the Mac that runs desktop
pgAdmin. A cloud executor has its own loopback address. Use the approved
read-only database role and enter the
password in pgAdmin when prompted. Keep passwords out of chat, shell commands,
environment files, and skill files. PostgreSQL authenticates the database login
separately from the tunnel.

| Data owner | Tunnel | Local address | Saved pgAdmin profile |
| --- | --- | --- | --- |
| Core (`server-dashboard`) | Cloud SQL Auth Proxy | `127.0.0.1:5433` | `Product DB (Live - READONLY)` |
| Raven/LLM (`llm-api`) | Google Cloud IAP bastion | `127.0.0.1:15432` | `LLM DB (Live - READONLY)` |

Choose Core for product, ticket, and customer data. Choose Raven for AI agent
configuration and runtime data. When a request only says "prod DB", use the
task context to identify the owner. Ask which database if the owner is unclear.

## Core via Cloud SQL Auth Proxy

Raphael's setup names `myalice-prod:asia-southeast1:prod`. Confirm that it is
the intended instance before changing a saved profile. Check the authorized
Google account and verify the instance's connection name.

```bash
gcloud sql instances describe prod --project=myalice-prod --format='value(connectionName)'
```

The proxy uses Application Default Credentials (ADC) and requires Cloud SQL
connect access, typically `roles/cloudsql.client`. If ADC is missing, sign in
locally with `gcloud auth application-default login`. On macOS, the proxy is
available via `brew install cloud-sql-proxy` if it is missing and installation
is requested. Check the listener with `lsof -nP -iTCP:5433 -sTCP:LISTEN` before
starting the proxy. Reuse the listener only after confirming its target.

```bash
cloud-sql-proxy --address 127.0.0.1 --port 5433 myalice-prod:asia-southeast1:prod
```

If the existing `prod-db-tunnel` helper is available, confirm it targets this
instance and loopback port before using it. If the instance is private-IP-only,
the proxy needs a route to the private address. Stop and report an IAM or
routing error if access cannot be established.

In pgAdmin, use database `alice` and the approved Core read-only role from the
saved profile (currently `readonly_user`) after confirming the target.

Reference [Raphael's proxy setup](https://alice-labs.slack.com/archives/D06P1FXRFB5/p1793273378671449)
and the [Cloud SQL Auth Proxy documentation](https://docs.cloud.google.com/sql/docs/postgres/connect-auth-proxy).

## Raven/LLM via the IAP bastion

Check the listener with `lsof -nP -iTCP:15432 -sTCP:LISTEN`. Reuse it only if
it forwards to the Raven host. The private IP appears in the forwarding command.
The pgAdmin host is the Mac's loopback address.

```bash
gcloud compute ssh sg-db-bastion \
  --project=myalice-prod \
  --zone=asia-southeast1-a \
  --tunnel-through-iap \
  -- -NT -L 127.0.0.1:15432:10.228.3.3:5432 -o ExitOnForwardFailure=yes
```

For a new or existing SSH key, follow the iTerm2 passphrase handoff in the
preflight. Enter the separate database password in pgAdmin. Use
database `llm` and the read-only login `llm_readonly`.

Reference [Alvi's bastion setup](https://alice-labs.slack.com/archives/D08B983757S/p1795513427538449)
and the [gcloud SSH documentation](https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssh).

## Connect and verify in pgAdmin

Leave the tunnel running in its iTerm2 tab. In the relevant saved profile, use the
loopback host and port above under **Properties → Connection**. Keep pgAdmin's
SSH tunneling option off because the external tunnel already supplies the route.
Use the approved SSL settings for the selected route. Desktop pgAdmin does not use application
`.env` settings. Modify an existing profile only when requested.

After verifying the route and profile, open pgAdmin's Query Tool and run
`SELECT current_database(), current_user;`. Confirm both match the intended
read-only profile before running bounded inspection queries. If either differs,
stop the inspection. When a task-owned tunnel is no longer needed and no other
session depends on it, stop it with **Ctrl+C** in its iTerm2 tab.
