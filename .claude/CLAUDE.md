# enso: agent guide

enso is a plugin for Claude Code: one story loop for every project, built on BMad's developer. `README.md` says how it
runs and which file is for whom. Read it first.

## This repository is public

- Push only when the user asks. Some projects load enso from GitHub, so each push is a release for them.
- Before a push that changes the plugin, raise `version` in `.claude-plugin/plugin.json`. Without a new number, these
  projects keep their old copy.
- Before a push, look for names of people, projects and companies, for local paths and for keys, also in the commit
  messages. Say in which file and line a hit is, but never print the name itself.
- No page names a project that uses enso. Write "a project" or "the practice app".

## What belongs here

- A rule that holds in every project belongs into the pages of enso. A rule of one project belongs into the settings of
  that project, in `_bmad/custom/enso.toml`.
- A new setting needs a default in `skills/enso/customize.toml` that fits a plain Flutter project.
- A date in brackets behind a rule means that the user decided it on that day. Change such a rule only with a new
  decision of the user.
- The loop is there to finish stories, not to make new ones. Check each new rule against that.

## Changing a page

- A project can load enso straight from this folder. Then a change is live in its next loop, also without a commit. A
  loop that already runs keeps the pages that it has rendered.
- The pages are templates. After a change, render them for a practice project with BMad's `render_skill.py` and read the
  result. No `{{` and no `{%` may be left in it.
- When a setting is new or has changed, update `skills/enso/scripts/check_settings.py` too.
- Keep the pages short. Every agent of a loop reads them, and that costs time and money in every run.
- When the way it runs changes, change the diagram and the steps in `README.md` too.
- A trial with agents costs real money. Estimate the price first, and ask the user before you start it.

## Writing

Write plain English in all files and commit messages, with lines of at most 120 characters. Commits follow
Conventional Commits.
