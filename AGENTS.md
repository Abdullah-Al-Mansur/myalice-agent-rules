# Repository instructions

This repository is the canonical distribution source for the private
`myalice-engineering` plugin. The owner's local global/workspace AGENTS files and
review references are the authoring authority. Update those local sources first,
then mirror them byte-for-byte to the package using the mappings in
`skills/myalice-engineering/references/review-execution.md`. Preserve unpublished
local differences; do not sync an older package over authoritative local files.
Keep the portable `plugin.json` and `.codex-plugin/plugin.json` identity, version,
and interface metadata synchronized.

For rule updates, preserve the owner's intent and do not silently weaken,
remove, or reinterpret a requirement. Keep reusable workflow instructions in
`SKILL.md` and detailed policies in `references/`.

Do not add secrets, credentials, personal access tokens, private runtime data,
or copied production payloads. Do not publish this repository or plugin publicly
unless the owner explicitly requests that exact action.
