# Myalice PostgreSQL in pgAdmin 4

Follow the [database access preflight](../SKILL.md#before-a-live-inspection).
Use desktop pgAdmin on the owner's Mac. When a tunnel or proxy is required,
run it on that Mac in a visible iTerm2 tab. Use the saved login for the
selected profile. If pgAdmin needs a password that is not already available,
let the user enter it in pgAdmin. Keep credentials out of chat and commands.

| Environment and owner | Route | pgAdmin endpoint | Saved pgAdmin profile |
| --- | --- | --- | --- |
| Staging Core (`server-dashboard`) | Direct, no tunnel | Verified staging Core endpoint | Existing staging Core profile |
| Staging Raven/LLM (`llm-api`) | Direct, no tunnel | Verified staging Raven endpoint | Existing staging LLM profile |
| Production Core (`server-dashboard`) | Cloud SQL Auth Proxy | `127.0.0.1:5433` | `Product DB (Live - READONLY)` |
| Production Raven/LLM (`llm-api`) | Google Cloud IAP bastion | `127.0.0.1:15432` | `LLM DB (Live)` |

Choose Core for product, ticket, and customer data. Choose Raven for AI agent
configuration and runtime data. When a request only says "prod DB", use the
task context to identify the owner. Ask which database if the owner is unclear.

For staging, identify the saved profile by its configured endpoint and database
owner. Connect directly without starting IAP or the Cloud SQL Auth Proxy.
If you cannot distinguish the staging targets, ask for the missing detail.

## Production Core via Cloud SQL Auth Proxy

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

## Production Raven/LLM via the IAP bastion

Check the listener with `lsof -nP -iTCP:15432 -sTCP:LISTEN`. Reuse it only if
it forwards to the Raven host. The private IP appears in the forwarding command.
The pgAdmin host is the Mac's loopback address. If the task also needs MongoDB
via IAP, follow the [shared session instructions](../SKILL.md#shared-iap-session-for-mongodb-and-live-ravenllm).
For Raven alone, start the missing forward with:

```bash
gcloud compute ssh sg-db-bastion \
  --project=myalice-prod \
  --zone=asia-southeast1-a \
  --tunnel-through-iap \
  -- -NT -L 127.0.0.1:15432:10.228.3.3:5432 -o ExitOnForwardFailure=yes
```

For a new or existing SSH key, follow the iTerm2 passphrase handoff in the
preflight. Select database `llm` under `LLM DB (Live)`. Its saved login
may have write privileges; all inspection must stay read-only.

Reference [Alvi's bastion setup](https://alice-labs.slack.com/archives/D08B983757S/p1795513427538449)
and the [gcloud SSH documentation](https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssh).

## Connect and verify in pgAdmin

Once the route is ready, focus an existing idle Query Tool tab for the verified
profile and database. If needed, switch a suitable idle tab to the verified
connection in place when pgAdmin supports it. Select a suitable tab yourself.
Leave tabs with unsaved SQL, open transactions or unclear state untouched.
If no tab is usable, ask which Query Tool tab can be made available.
Preserve saved settings. For production, check the loopback host and port in
**Properties → Connection**. The external proxy or IAP forward supplies the
route. Retain the approved SSL settings.

On that connection, start a read-only transaction and check its identity:

```sql
BEGIN READ ONLY;
SELECT current_database(), current_user, current_setting('transaction_read_only');
```

Continue only when the database and login match the intended profile and
`transaction_read_only` is `on`. Run bounded, side-effect-free reads in that
same transaction, then `ROLLBACK` to release it. On a mismatch, roll back and
recheck the target. Repeat the check after reconnecting or starting a new
transaction. Keep any required tunnel open until its consumers finish.
