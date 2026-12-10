---
name: myalice-database-access
description: Load for every Myalice diagnosis and before inspecting PostgreSQL, MongoDB, or Qdrant in staging or production, including deployed index and query-plan checks. Select the environment-specific dashboard, database profile, or tunnel and verify the target before read-only inspection. Covers pgAdmin, Compass, mongosh, scripts, and iTerm2 passphrase prompts.
---

# Myalice database access

## Before a live inspection

1. Identify the environment and database owner or cluster. For Qdrant, follow
   [Qdrant collections](#qdrant-collections). For direct PostgreSQL
   access use [the pgAdmin routes and profiles](references/postgresql-pgadmin.md). Staging
   Core and staging Raven/LLM connect directly in pgAdmin. Verify the saved
   staging endpoint and database for the requested owner; skip tunnel setup.
   Staging and production MongoDB both require the verified proxy described
   below. Source, migration, and exported-index checks can proceed offline.
2. For a tunneled route, on the Mac running the client verify the listener, its
   owning process and forwarding arguments or proxy configuration against that
   route. Check the client's actual host and port or SOCKS settings and cluster.
   An open client, a saved profile name, or an occupied port alone proves none
   of these. Reuse a matching tunnel. If an open session cannot be tied to
   the verified route, reconnect through that route. Reuse a suitable idle
   client tab or open a new one. Leave unrelated listeners and active
   sessions in place.
3. Run tunnel and proxy commands in a visible **iTerm2** tab on that Mac.
   Reuse an idle shell or open a new tab yourself if none is available.
   Keep the command in the foreground and the tab open. If a key
   passphrase is requested, including when creating a key, tell the user
   immediately which tab and tunnel are waiting. Let the user type the
   passphrase directly at the iTerm2 prompt. Never request it in chat, enter
   it for the user, or capture the prompt interaction. Wait for the handoff,
   then verify the listener, its target, and the client settings again.
4. Connect through the verified route and perform the database-specific
   identity and reachability checks before reading application data. Use only
   read-only operations in every environment, even with a write-capable login.
   If a required Mac, route, target or credential handoff is unavailable,
   report the missing prerequisite and continue independent work. Never bypass
   a required tunnel with a direct connection or a cloud runner's localhost.

## Qdrant collections

Use the dashboard for the requested environment. If the environment is unclear,
confirm it before opening a collection.

- [Live collections](https://a6c8f7d0-4956-4d9f-9c19-3de9447f9316.europe-west3-0.gcp.cloud.qdrant.io/dashboard#/collections)
- [Stage collections](https://qdrant.stage.llm-api.myalice.ai/dashboard#/collections)

For direct dashboard access, follow the workspace tab and sign-in rules and
verify the hostname against the selected environment before inspecting any
collection. Use the port-forward below for staging REST or gRPC access. To
use a browser through the forward, open
`http://127.0.0.1:6333/dashboard#/collections` after verifying the staging target.

### Staging REST and gRPC port-forward

1. On the client Mac, confirm the staging Kubernetes context and check both
   loopback ports for listeners. Reuse forwards only when the owning process
   targets the staging `qdrant` namespace and `svc/qdrant`. If a required port
   is occupied by another process, report the conflict and leave it running.
2. When both ports are free, run one foreground session in iTerm2:

   ```bash
   kubectl --context gke_chrome-weft-325016_asia-southeast1-a_myalice-stage \
     --namespace qdrant port-forward --address 127.0.0.1 svc/qdrant 6333:6333 6334:6334
   ```

   If one port already has a verified staging forward, forward only the missing
   port with the same context, namespace, and service.
3. Confirm that the intended forwarding process owns both listeners. From
   that Mac, verify REST on `127.0.0.1:6333`:

   ```bash
   curl --noproxy 127.0.0.1 --fail --silent --show-error --max-time 10 \
     --write-out '\nHTTP %{http_code}\n' http://127.0.0.1:6333/readyz
   ```

   Record the HTTP status and readiness response. A verified staging run
   returned HTTP 200 and `all shards are ready`. Verify gRPC separately on
   `127.0.0.1:6334` with the Qdrant client's `qdrant.Qdrant/HealthCheck` RPC
   and a bounded timeout. Record failures separately. Use approved read-only
   credentials if required and keep them out of commands and logs.
4. When the task's clients finish, stop the temporary session you started with
   **Ctrl+C** and confirm its listeners closed. Leave reused sessions running.

See [Alvi's staging service reference](https://alice-labs.slack.com/archives/D08B983757S/p1796823595439749),
[Kubernetes port-forward](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/),
and [Qdrant readiness](https://api.qdrant.tech/api-reference/service/readyz).

## MongoDB access

Prefer the Google Cloud IAP bastion for staging and production when the Google
account already has access. Use the NordVPN route when requested or when IAP is
unavailable. Both routes use loopback SOCKS5 proxies and leave the Mac's default
network route alone. A cloud executor has its own localhost.

Use authorized read-only MongoDB credentials and bounded checks. Preserve the
original MongoDB URI, host discovery, and TLS settings. Confirm reachability
with a MongoDB `ping` through the verified proxy. A ping confirms reachability
only. Match the configured cluster hosts and database to the requested
environment before reading documents or indexes.

## Google Cloud IAP bastion

1. Check `lsof -nP -iTCP:11080 -sTCP:LISTEN`. Reuse the existing listener if it
   belongs to the authorized SSH tunnel. If the port belongs to another process,
   identify it before choosing a different loopback port.
2. For MongoDB alone, start the missing tunnel in iTerm2 using an authorized
   Google Cloud account. Follow the passphrase handoff above if SSH prompts.

   ```bash
   gcloud compute ssh sg-db-bastion \
     --project=myalice-prod \
     --zone=asia-southeast1-a \
     --tunnel-through-iap \
     -- -NT -D 127.0.0.1:11080 -o ExitOnForwardFailure=yes
   ```

3. In Compass, select **Stage MongoDB via IAP** or **Live (Read Only) MongoDB
   via IAP** for the requested environment. To set up a missing profile,
   duplicate the corresponding saved connection and set **Advanced Connection
   Options → Proxy/SSH → Socks5** to `127.0.0.1` on port `11080`. Both profiles
   can share one tunnel. For `mongosh`, use the same port in the URI options
   below.

### Shared IAP session for MongoDB and live Raven/LLM

When the task needs both MongoDB via IAP and production Raven PostgreSQL,
verify the listeners on `127.0.0.1:11080` and `127.0.0.1:15432`. If both
ports are free, run this single command in one iTerm2 tab:

```bash
gcloud compute ssh sg-db-bastion \
  --project=myalice-prod \
  --zone=asia-southeast1-a \
  --tunnel-through-iap \
  -- -NT -D 127.0.0.1:11080 \
  -L 127.0.0.1:15432:10.228.3.3:5432 -o ExitOnForwardFailure=yes
```

Verify both forwards after authentication. Compass uses the SOCKS5 port;
pgAdmin uses the Raven port. Reuse each verified forward already running.
If only one is missing, start only that forward on its free port. Leave
occupied ports and other sessions intact. Inspect each database through its
own verified client profile. Production Core uses its separate Cloud SQL Auth
Proxy and staging PostgreSQL uses its direct profile.

### Stop the IAP tunnel

- **Foreground.** Press **Ctrl+C** in the iTerm2 tab running `gcloud compute ssh`.
- **Background with an SSH control socket.** Set `IAP_CONTROL_SOCKET` to the
  socket path passed to `ssh -S` when starting that session and run:

  ```bash
  ssh -S "$IAP_CONTROL_SOCKET" -O exit sg-db-bastion
  ```

Check `lsof -nP -iTCP:11080 -sTCP:LISTEN` again. No output means nothing is
listening on the default IAP port. Stopping the tunnel disconnects every
Compass session using it and, for a combined session, pgAdmin on port 15432.
Stop a task-owned session only when its consumers are finished. Also check
port 15432 after stopping a combined session.

## NordVPN Wireproxy fallback

1. Check `lsof -nP -iTCP:1080 -sTCP:LISTEN` and reuse Wireproxy if it is already
   running with the approved configuration. For a manual session, run
   `~/.config/mongo-vpn/bin/wireproxy -c ~/.config/mongo-vpn/wireproxy.conf`
   in iTerm2 and stop it with **Ctrl+C**. The legacy Docker setup uses the
   same WireGuard profile and port, so run only one of those two at a time.
2. For troubleshooting, run
   `curl -4fsS --max-time 15 --noproxy '' --proxy socks5h://127.0.0.1:1080 https://api.ipify.org`
   and compare with `~/.config/mongo-vpn/expected-exit-ip.txt`. Compare with a
   direct request using `--noproxy '*'` to confirm route separation. Keep the
   native NordVPN app disconnected when the Mac needs its normal route.
3. In Compass, select **Live (Read Only) MongoDB via VPN**, which uses SOCKS5 at
   `127.0.0.1:1080`. If the WireGuard profile is missing or revoked, use Nord
   Account's Dedicated IP download flow with the account owner. Keep the
   private profile under `~/.config/mongo-vpn/secrets/` with mode `0600` and
   keep its key out of tool output and chat.

## mongosh and scripts

Add `proxyHost=127.0.0.1&proxyPort=11080` to the MongoDB URI options for IAP,
or use `proxyPort=1080` for Wireproxy. Omit credentials from the shell
command and use `mongosh --username ... --password` to prompt locally. Scripts
should use their MongoDB driver's SOCKS5 support.
