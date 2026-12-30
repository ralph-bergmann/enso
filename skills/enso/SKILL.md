---
name: enso
description: Use when the user starts enso with stories, e.g. "/enso:enso 14.3 14.18", so that they are checked, built, reviewed and tested after a single approval.
argument-hint: "<story> [<story> …] [rough|detailed] [hints for the build]"
disable-model-invocation: true
---

# enso

Run this command once, without changing the working folder. `{project-root}` is the nearest folder that holds `_bmad/`,
from the working folder upward. `{skill-root}` is the folder of this skill.

```bash
uv run --no-cache "{project-root}/_bmad/scripts/render_skill.py" --project-root "{project-root}" --skill "{skill-root}" --require-version 2
```

- The user names a level for the preview → add `--set workflow.preview=rough` or `--set workflow.preview=detailed`.
- The command prints the loop, with the settings of this project filled in. Follow it.
- The script is missing → enso is not set up here. Tell the user to type `/enso:setup`, and stop.
- `HALT` because of `--require-version` → BMad is too old here. Offer to update it with the skill
  `bmad-core-tools:bmad`, then run the command again.
- `HALT` because the settings have keys that enso does not declare → tell the user which, and that `/enso:setup` repairs
  that. Then stop.
- Any other `HALT: <reason>` → tell the user the reason and stop.
- Anything else that fails → show the user the output and stop. Never follow the sources of the pages directly.
