# Decisions that last

A decision gets a page of its own in `{{ workflow.decisions }}/` when later stories must follow it, or when somebody
would undo it without knowing the reason. What one story decided for itself gets no page. What only repeats a rule
that is written somewhere gets none either.

## The page

One page, `NNNN-<short-title>.md`, with the next free number. The title is the decision. Write it for people: whoever
reads it a year from now must understand it without this story, without an AI tool and without other pages.

```markdown
# 0004: At most five connection attempts in five minutes

Date: 2026-09-14 · Status: accepted

**Context.** The app looks for the machine again when the connection is lost. More attempts would find it sooner. But the
machine counts the failed ones: after the sixth within five minutes it switches its Bluetooth off for ten minutes, and
only its power button brings it back earlier.

**Decision.** We never make more than five attempts in any five minutes.

**Rejected alternatives.** *Try until the machine is back:* it locks us out, and the user has to walk to the machine. *A
setting for the user:* nobody can judge the number without knowing the machine.

**Consequences.** The machine never locks us out. Whoever wants the app to try for longer must make the pauses longer.
```

- A decision that the user approved with a preview is `accepted`. One that came up during a build is `proposed`, until the
  user accepts it.
- Never rewrite a page that is accepted. A new decision gets a new page. The old one keeps its text, and its status
  becomes "superseded by [0009](0009-….md)".

## The index

`{{ workflow.decisions }}/index.md` has one line for each decision that holds. A proposed one gets its line too, with
"(proposed)" behind it, so that the next story finds it. A superseded or rejected one leaves the index. The last column
works like the description of a skill: by it, people and agents choose which page to open.

```markdown
| | Decision | Read it when you work on |
| --- | --- | --- |
| [0004](0004-connection-attempts.md) | At most five connection attempts in five minutes | connecting, retries, timeouts |
```
