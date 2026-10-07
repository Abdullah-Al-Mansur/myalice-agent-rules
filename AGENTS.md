# Repository instructions

This repository is the canonical source for the private `myalice-engineering`
plugin. Keep the portable `plugin.json` and `.codex-plugin/plugin.json` identity,
version, and interface metadata synchronized.

For rule updates, preserve the owner's intent and do not silently weaken,
remove, or reinterpret a requirement. Keep reusable workflow instructions in
`SKILL.md` and detailed policies in `references/`.

Do not add secrets, credentials, personal access tokens, private runtime data,
or copied production payloads. Do not publish this repository or plugin publicly
unless the owner explicitly requests that exact action.
