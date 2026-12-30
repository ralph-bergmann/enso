# enso

One story loop for every project. You name the stories, you see how each one will be built, and you say yes once. Then
BMad's developer builds and reviews them, and enso does the rest: pictures, proof, gate, books and a report.

It is built for BMad 7.3. On 2026-12-27 it built its first stories in a real project.

```text
/enso:enso 14.3 14.18
```

Behind the stories you can write `detailed` for a plan as a file, and hints for the build.

## How it runs

The yellow steps need you. Everything in the dashed box happens while you are away.

```mermaid
flowchart TD
    start(["You name the stories"])
    check["Sofia checks each story"]
    preview["A preview shows<br/>how each one will be built"]
    yes(["You say yes, once for everything"])
    report(["You read the report"])

    subgraph alone[" "]
        build["Build, test and review,<br/>one story after the other"]
        look["Second look:<br/>pictures, proof, last fixes"]
        fix["Fix run for what is left,<br/>at most two"]
        gate{"Gate"}
        repair["Fix run for the gate,<br/>at most two"]
        books["Books:<br/>stories done, list ticked"]
    end

    start --> check --> preview --> yes --> build --> look --> fix --> gate
    gate -->|green| books --> report
    gate -->|red| repair --> gate
    gate -->|"still red, or only<br/>you can decide"| report

    classDef you fill:#fde68a,stroke:#b45309,color:#1f2937
    class start,yes,report you
    style alone fill:none,stroke:#9ca3af,stroke-dasharray:4 4
```

1. **Check.** enso checks its settings, the branch, open changes and the state of each story. Then Sofia, BMad's
   product owner, checks each story and completes its text. What she cannot decide becomes a question to you.
2. **Preview.** For each story, an agent reads the code and shows how the story will be built: what is new, what is
   reused, what the agent decided, which old flaws at these places it repairs too, and each new decision that later
   stories must follow.
3. **Your yes.** You get one message with all stories, previews and questions, and each question comes with a
   recommendation. Nothing is built before your yes. When you change how a story behaves, an agent checks that against
   the code first, and a gap that only you can decide comes back to you at once. When the loop says that it runs alone,
   nobody asks you anything until the report.
4. **Build.** Amelia, BMad's developer, builds one story after the other, each with a fresh agent. Each story is
   reviewed, and she fixes what the review found. Then enso sorts what is left open. It repairs every flaw of the stories
   in this loop, and each small one that the app had before. When a later story works at the same place, that story
   repairs it first.
5. **Second look.** After the last story, enso looks at pictures of what has changed, if the project says how to take
   them. One agent for each story checks what was asked and what proves it. Another one reads the last fixes, which
   nobody has reviewed yet. Then one fix run works off what is left to repair and needs no decision of yours. When it
   finds one more flaw that matters and has a small repair, a second fix run follows, but never a third.
6. **Gate.** The full test run of the project comes after the last change. When it is red, enso looks for all failures,
   and at most two fix runs repair them. What is still red then, or what only you can decide, becomes one question at
   the end of the report. Until that is settled, the stories count as built, not as done.
7. **Books.** When the gate is green, enso marks the stories as done and ticks them in your list. Then come the last
   steps of the project, for example to publish something.
8. **Report.** It says what was built, what proves it, and what waits for you. A repair that you decide then is done at
   once. It also proposes what the next loop can do better, in the settings of the project and in enso itself.

A loop is there to finish stories, not to make new ones. So it proposes one new ticket at most, unless an old fault is
severe. A big fault that the app had before stays noted in the result file of the story. The preview of the next story
that works at its place brings it up, and you decide whether that story repairs it too.

In the desktop app, enso names its session after the stories, for example `Enso loop 14.3 14.18`, and keeps the Mac
awake while it works alone. In the terminal you do both yourself. Every half hour, a timer lets the waiting session read
its prompt cache, because writing it again would cost many times as much. The timer does nothing else, so after a usage
limit the loop goes on only when you write.

## Load it into a project

Once on each computer, in any folder:

```bash
claude plugin marketplace add ralph-bergmann/enso
```

Then in the folder of each project:

```bash
claude plugin install enso@enso --scope local
```

Then start a new session there and set it up:

```text
/enso:setup
```

It sets up BMad when that is missing, looks at the project, and proposes the settings in one message. For choices such
as the depth of the review, it explains each option. When you have an old loop skill, name it behind the command: enso
turns its rules into settings, and leaves the skill as it is.

Run the same command after enso has changed. It then asks only about settings that are new or gone. For that it notes in
`_bmad/custom/config.toml` which ones you have been asked about.

### To work on enso itself

Clone this repository, and run this in its folder instead of the first command:

```bash
claude plugin marketplace add ./
```

Claude Code then reads enso straight from that folder, so a change is there in the next session, also without a new
version. Only one of the two sources can be there at a time, because both have the name `enso`.

## Settings

`skills/enso/customize.toml` lists the settings with their defaults, which fit a plain Flutter project. A project puts its
own values into `_bmad/custom/enso.toml`. What only you want there goes into `_bmad/custom/enso.user.toml`, which git
ignores. The skill `bmad-core-tools:bmad-customize` writes both files for you.

Two more files of BMad count, because enso uses its product owner and its developer: `bmad-agent-po.toml` holds your
questions for each story, and `bmad-agent-dev.toml` holds how deep a review goes. Reviewers of your own belong into
`enso.toml`.

At its start BMad makes finished pages from enso and these settings, in `_bmad/render/enso/`. A loop that already runs
keeps its pages, so you can change enso meanwhile.

## Several loops at once

This is an experiment, for jj repositories with `.git` beside `.jj`. With `workspace = true`, each loop makes a jj
workspace beside the project, for example `app-enso-14.3`, and works only there. So you can start a second loop in
another session, and go on working in the project yourself.

- A workspace starts at your last local commit. Do not rewrite that commit while a loop runs, for example with
  `jj rebase`.
- It has build folders of its own. So the first build takes longer, and each loop needs the room for them.
- At the end the loop asks whether to bring its work back and to delete the workspace. After your yes it merges in the
  workspace, resolves the conflicts, and runs the gate again when the project has moved. Your project changes only when
  that is green.

## With an API key

On a Claude subscription the cache of a session lives an hour. With an API key it lives five minutes, and every call of
the timer would write it again. Such a project needs this entry in its `.claude/settings.local.json`:

```json
{ "promptCacheTtl": "1h" }
```

## What is where

| File | Who reads it |
| --- | --- |
| `skills/setup/SKILL.md` | The session that sets enso up |
| `skills/enso/workflow.md` | The session, from the start to the last build |
| `skills/enso/references/loop-end.md` | The session, after the last build |
| `skills/enso/references/workspace.md` | The session, only when the loop has a workspace of its own |
| `skills/enso/references/rules.md` | Every agent that builds or fixes |
| `skills/enso/references/preview.md` | The agents that show you how a story will be built |
| `skills/enso/references/proof.md` | The agents that check what was asked and what proves it |
| `skills/enso/references/decisions.md` | Whoever writes down a decision |
| `skills/enso/scripts/check_settings.py` | Nobody. The loop runs it at its start. |
| `agents/conductor.md` | The agent that leads the build of one story |

A date in brackets behind a rule means that the user decided it on that day. Change such a rule only with a new decision.

A rule that holds in every project belongs here, and a rule of one project belongs into its settings. No page here names a
project.
