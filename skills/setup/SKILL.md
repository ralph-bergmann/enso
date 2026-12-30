---
name: setup
description: Use when the user types "/enso:setup", to set up enso in a project, to bring its settings up to date after enso has changed, or to turn an old loop skill into settings of enso.
argument-hint: "[<path or name of an old loop skill>]"
disable-model-invocation: true
---

# enso: set up and update

Look first, then propose, then ask once. Write nothing before the user's yes, except what step 1 repairs. Speak the
user's language.

- `{enso}` is the folder `enso` beside the folder of this skill. Its `customize.toml` says what each setting is for.
- `{project-root}` is the nearest folder that holds `_bmad/`, from the working folder upward. Without one it is the
  top folder of the repository.
- `<method>` is the folder `skills` in the `installPath` of the plugin `bmad-method`, as `claude plugin list --json`
  shows it.

## 1. What must be there

| Needed | When it is missing |
| --- | --- |
| `uv` | BMad's scripts run with it. Tell the user, and stop. |
| The plugins `bmad-core-tools` and `bmad-method`, both enabled | Show the commands below, and stop: a new plugin is there only after a restart. |
| A git repository | The loop commits with git. In a jj repository without `.git` beside `.jj`, offer `jj git colocation enable`. Without any repository, tell the user, and stop. |
| `{project-root}/_bmad/scripts/render_skill.py` | Run the skill `bmad-core-tools:bmad` with `setup`, and then go on here. |

```bash
claude plugin marketplace add bmad-code-org/bmad-plugins
claude plugin install bmad-core-tools@bmad
claude plugin install bmad-method@bmad
```

## 2. What is open

The settings of a project are in `{project-root}/_bmad/custom/enso.toml` and `enso.user.toml`. `review`, how deep a
review goes, counts as one too, but it belongs to BMad's developer and is in `bmad-agent-dev.toml` beside them. This
command shows the names of all settings that the user has been asked about:

```bash
uv run --no-cache "{project-root}/_bmad/scripts/resolve_config.py" --project-root "{project-root}" --key modules.enso.asked
```

- **First setup:** neither file of enso exists. All settings are open.
- **Update:** only these are open:
  - **New:** a setting that no file sets and that the command does not name.
  - **Gone:** a key that the first check of step 6 calls unknown. The loop does not start with it. When a new setting
    does its work now, propose to move the value there. Else propose to delete it.

When nothing is open and the call names no old skill, show the values that hold now in a short table, and stop.

## 3. Look at the project

Never ask what the project can answer. Look at its CI, its build files, its README, `CLAUDE.md` and `AGENTS.md`, and
at the last commits. Of the open settings, propose a value for these:

- `gate`: the command that the CI or the README calls the full check, else one line from the tools of the project.
- `checks`: for each step of the gate its small form, for the changed files only.
- `commit`: `git commit`, with the options that the project needs.
- `story_list` and `decisions`: files and folders that are there already.
- `size_paths`: the folders with code, without generated files and tests.

All others keep their defaults on the first day. They grow with the loops, because nobody knows yet what a red gate or
a reviewer will teach. Name them in one sentence. In an update, explain each new setting instead, with its default.

## 4. An old loop skill

Only when the user names one. Read all of it, with its pages and scripts, and read `{enso}/workflow.md` and the pages
in `{enso}/references/`. Then each of its rules goes onto one pile:

1. **enso does that already.** Leave it out.
2. **It holds only in this project.** It becomes a setting. Shorten the text, but keep commands, paths, limits and the
   dates of decisions exactly.
3. **It contradicts enso, or enso has no place for it.** It becomes a question, with your pick.

Do not copy what `CLAUDE.md` or `AGENTS.md` says, because every agent reads them anyway. Write the draft of
`enso.toml` into your scratchpad, and show its path and the number of rules on each pile, with the third pile in full.
Never change or delete the old skill. Tell the user that both can be started as long as it is there.

## 5. One message

1. A table of your proposals: the setting, the value, and where you have it from.
2. The open settings with fixed options. Show every option with one line on what it means, and your pick:
   - `review`: this command shows the levels and what BMad says about them. Add that a deeper review takes longer: at
     `high`, reviews and their repairs took almost half of the building time in a loop that was measured. Reviewers of
     the project's own run only at `high`.

     ```bash
     uv run --no-cache "{project-root}/_bmad/scripts/resolve_customization.py" --skill "<method>/bmad-agent-dev" --project-root "{project-root}" --key workflow.review --key workflow.review_levels
     ```
   - `preview`: `rough` or `detailed`.
   - `workspace`: only when the project has a folder `.jj`. Say that it is an experiment.
3. In a first setup, three questions:
   - Are there rules that every agent must know, or an old loop skill? "Not yet" is a good answer. A rule becomes part
     of `rules`, and an old skill leads back to step 4.
   - Does this project run with an API key? Then the cache of a session lives five minutes instead of an hour, and the
     project needs `"promptCacheTtl": "1h"` in `.claude/settings.local.json`.
   - May the gate run once at the end? Your pick is yes, because nobody knows before that whether the command works.
4. One question at the end: does the user approve all of it, with your picks?

When the user changes something, show only what is different now, and ask for the yes to that part.

## 6. Write and check

1. Write into `enso.toml` only what differs from the default, with a comment where the reason is not obvious. Keep
   what is there already. What only this user wants goes into `enso.user.toml`. `review` goes into
   `bmad-agent-dev.toml`, below `[workflow]`.
2. Write into `{project-root}/_bmad/custom/config.toml`, below `[modules.enso]`, `asked` with the names of all
   settings in `{enso}/customize.toml` and `review`. Keep the other entries of the file.
3. Run these checks, and repair what they find. The last one must not begin with `HALT`:

   ```bash
   uv run --no-cache "{project-root}/_bmad/scripts/resolve_customization.py" --skill "{enso}" --project-root "{project-root}" --check
   python3 -I "{enso}/scripts/check_settings.py" "{project-root}" "<method>"
   uv run --no-cache "{project-root}/_bmad/scripts/render_skill.py" --project-root "{project-root}" --skill "{enso}" --require-version 2
   ```
4. When the user allowed it, run the gate once, with `run_in_background` of the Bash tool. When it is red, say which
   steps are red. Do not repair them, because that is work of its own.
5. Tell the user what is set now and in which files, and that these belong into a commit. Commit only when the user
   asks. The first loop starts with `/enso:enso <story>`. Without stories, `bmad-method:bmad-agent-po` writes some
   first.
