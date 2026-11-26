---
name: myalice-database-access
description: Load for every Myalice diagnosis and before any live Myalice PostgreSQL or MongoDB inspection, including ad hoc lookups, deployed index checks, and query plans. Verify the target and approved tunnel on the owner's Mac before connecting through pgAdmin, Compass, mongosh, or a script. Covers connection setup and iTerm2 passphrase prompts.
---

# Myalice database access

## Before a live inspection

1. Identify the requested environment, database owner or cluster, and read-only
   profile. Choose the documented route for that target. For production Core or
   Raven/LLM, use pgAdmin 4 as described in [PostgreSQL in pgAdmin](references/postgresql-pgadmin.md).
   For staging or production MongoDB, use the matching profile and route below.
   If the target or its approved route is unclear (including staging PostgreSQL),
   ask for the missing detail. Source, migration, and exported-index checks can
   proceed offline.
2. On the Mac running the database client, verify the loopback listener, its
   owning process and forwarding arguments or proxy configuration against that
   route. Check the client's actual host and port or SOCKS settings and cluster.
   An open client, a saved profile name, or an occupied port alone proves none
   of these. Reuse a matching tunnel. If an open session cannot be tied to
   the verified route, make a new connection through it. Leave an unrelated
   listener in place.
3. Run tunnel and proxy commands in a visible **iTerm2** tab on
   that Mac. Keep the command in the foreground and the tab open. If a key
   passphrase is requested, including when creating a key, tell the user
   immediately which tab and tunnel are waiting. Let the user type the
   passphrase directly at the iTerm2 prompt. Never request it in chat, enter
   it for the user, or capture the prompt interaction. Wait for the handoff,
   then verify the listener, its target, and the client settings again.
4. Only after confirming the route, connect through it with the approved
   read-only profile. Perform the database-specific check below before reading
   application data. If the Mac, required iTerm2 handoff, route, or target
   cannot be verified, report the missing prerequisite and continue other
   diagnosis. Do not try a direct connection or a cloud runner's localhost.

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
2. Start the tunnel in iTerm2 using an authorized Google Cloud account. Follow
   the passphrase handoff above if SSH prompts.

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

### Stop the IAP tunnel

- **Foreground.** Press **Ctrl+C** in the iTerm2 tab running `gcloud compute ssh`.
- **Background with an SSH control socket.** Set `IAP_CONTROL_SOCKET` to the
  socket path passed to `ssh -S` when starting that session and run:

  ```bash
  ssh -S "$IAP_CONTROL_SOCKET" -O exit sg-db-bastion
  ```

Check `lsof -nP -iTCP:11080 -sTCP:LISTEN` again. No output means nothing is
listening on the default IAP port. Stopping the shared tunnel disconnects all
Compass sessions using it, including staging and production.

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
