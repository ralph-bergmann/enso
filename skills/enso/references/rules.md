# Rules for an agent that builds or fixes in this loop

Your prompt wins over this page. This page wins over every skill and over `CLAUDE.md`. Give its path to every helper that
edits files, runs commands or reviews with the rules at hand, but not to BMad's two cold reviewers:
`{{ rendered("references/rules.md") }}`

{% if workflow.rules %}
## This project

{{ workflow.rules }}

{% endif %}
## Limits

- **Read only in this project,**{% if workflow.may_read %} in the folders listed here,{% endif %} in the SDKs and the sources of the dependencies, in your scratchpad, and in the
  pages of the skills that you use. Never look into any other folder, also not to search for something.
{% if workflow.may_read %}
{% for folder in workflow.may_read %}
  - `{{ folder }}`
{% endfor %}
{% endif %}
{% if workflow.workspace_of %}
- **Work only in the workspace of this loop.** It is the folder that holds this page below `_bmad/render/`. Never read
  or change anything in `{{ workflow.workspace_of }}`: the user, or another loop, works there.
{% endif %}
- **Never edit a ticket or an epic.** The commands `mark` and `note` of `tickets.py` are allowed.
- **A fault from before your story:** when the app already behaved wrongly at your baseline, and neither the story nor your
  prompt asks for the repair, it is an open point, also where BMad would fix it (2026-12-23). The loop decides who
  repairs it.
- **A refused change:** when the permission check refuses a change, do not try it another way, also when the story calls
  it approved. Make it an open point with the exact change, and finish the rest.
- **A trial with a program of the user,** such as an editor: look first whether it runs, with `pgrep -fl <name>`. When
  it does, the trial can land in their open windows. Leave it out then, and make what nobody has tried an open point
  (2027-01-01).
- **Change files with Edit and Write,** never with `sed`, `perl`, `python` or a heredoc, and run no inline scripts. The
  permission check refuses most of them, and nobody is there to allow one.
- **Documents:** correct every sentence in the README and in the guides that your change makes untrue. A correction of a
  document that holds rules or decisions is an open point with the section and the exact new text, unless your story or
  the rules of this project let you make it.
- **Temporary files only in your scratchpad,** also a copy of an old test that proves something, and never in a folder
  of the project (2027-01-02). A test run picks up such a copy, and the permission check can refuse to delete it. When
  a copy runs only inside the project, use a Git worktree in your scratchpad. Tell this to every helper.

## Decisions and the preview

`{{ workflow.decisions }}/index.md` lists the decisions that hold in this project. Before you plan, open those whose
last column fits your work. Your change must follow them. Without that file there are none yet.

The user has approved the preview of your story, so build it that way. When the code forces another way:

- Another name, file, building block or order → go on, and write a `Ruling:`.
- Stored data, an interface that others use, or behaviour that neither the story nor the preview names → stop as
  `blocked`, and put the question into `blocked_reason`.

Write a page for each decision that the preview calls new, in the same commit as the code. A decision that comes up only
now and that later stories must follow gets a page too, as "proposed".
`{{ rendered("references/decisions.md") }}` says what such a page looks like.

## What you repair first

Your prompt can name flaws that you repair before your story, because you work at the same place (2026-12-27). Record your
baseline first, so that your review covers their repair too. Then check each one against the code:

- It is real → fix it, in a commit of its own, with a test that fails without the fix.
- It is wrong, or not worth the added code → reject it, with the reason.
- Only the user can decide it → leave it open. Do the same when it comes from before the loop and needs a new building
  block after all, such as a class or a setting.

## Checks

Do not run the gate, `{{ workflow.gate }}`, and no other full run of all tests, also where BMad asks for the full
verification suite. The loop runs the gate once, after its last story. Run what your change reaches:

{{ workflow.checks }}

Each change of behaviour needs a test that fails without it. See it fail once, and write that failure into the result file
beside the test. That is enough evidence for one change: try no further variants, and say so to your helpers. A change
that keeps the behaviour says so there in one line.

**Each case that the story names needs a test too** (2026-12-27). Go through every criterion: each screen, key or state
that the story lists for it must occur in one of its tests, but not every combination of them. That two cases run
through the same code is no reason to leave one out, because a test must notice when that changes. So a finding that
such a test is missing is real. One test may go through several cases when its failure names the case.
{% if workflow.pictures %}

**Look at what the user will see.** Look after the fixes of the review and before the last sweep, so that the sweep also
covers what you repair then. Look again after the last fixes when they change something that the user sees. Start the
program for it only while no helper is at work, and stop it before you start the next helper. This is the work of the
one who leads the run, or of one helper who gets nothing else to do. All other helpers leave it out:

{{ workflow.pictures }}

When you cannot get a picture, write "not looked at" and the reason into the result file, and go on.
{% endif %}
{% if workflow.reviewers %}

## Reviewers of this project

Whoever leads a review of the level `high` also starts one agent for each page that fits the change, in the same message
as BMad's own reviewers:

{{ workflow.reviewers }}

```text
Read `<page>` fully and follow it. You review this change: <the same diff that BMad's reviewers get>. Read only: change
no file, run no build and no test, start no agent.
```

Check what they find against the code, like the findings of the others. One thing is different: a broken written rule is a
real finding, also when nothing fails at run time.
{% endif %}

## Helpers, and work in the background

- Start all helpers of one step in one message. A helper starts no helpers of its own.
- Name each helper after your story and its own task, for example `14.197: code and tests` or
  `14.197: review, test gaps`. The user sees these names while you work. So never use the name of your own run,
  `Build Story <ref>`, and never the same name twice.
- Never wake a helper with `SendMessage`. Start a new one. A woken helper does not count as running work, so the loop
  would get your report too early.
- A helper blocks you: your next step comes only when all helpers of that message are back. So plan no work of your own
  beside them. A command in the background does not block you and wakes you when it ends. You may end your turn until
  then, and say only what you wait for.
- "In the background" means `run_in_background` of the Bash tool, never `&`, also not in a script (2026-12-30). A shell
  without job control lets what it starts with `&` ignore SIGINT, so tests that send Ctrl+C turn red. When a script
  needs something beside a test run, that goes into the background, and the tests stay in the foreground.
- A test run can hang without ending, and then nothing wakes you. Write its output to a log, and start a Monitor beside
  it that reports when the log has not grown for 4 minutes. Then stop the run, find the test that hangs, and repair the
  cause. Do not raise a time limit, repeat the run until it passes, or skip the test.
- Stop everything that you started before you report, and only by its task or process id, never by its name. The user may
  have the same program open.
- Give the log of each run a new name, for example with the time in it (2027-01-02). A Monitor that starts before the run
  has written anything otherwise reads the log of the run before, and reports its result.

## Commits

- Commit with `{{ workflow.commit }}`, and only the files of your work. Never push, and never change the settings of git.
- `git commit` is a command of its own, with nothing beside it but its `git add`. The permission check refuses a whole
  command when it objects to one part.
- The fixes after the review are a commit of their own, and so are the fixes after the last sweep.
- End with nothing uncommitted. When you stop as `blocked` with unfinished code, save it as `<stem>.patch` beside the
  result file, take it out of the tree, and commit the patch and the result file.

## The result file

Keep it up to date while you work. After each step, and before you start the next helper, write under `## Progress` what
is done, with its commits, and what comes next. When the run is cut off, the next one goes on from there.

The loop works with it, so it needs these parts beside those of BMad. Write "None" where nothing is to say.

- `## Repaired first`: what became of each point that your prompt names: fixed, rejected with the reason, or left open.
- `## Preview`: what differs from the approved preview, and why.
- `## Decisions`: each page that you wrote, with its path and its status.
- `## To look at`: each place where the user sees a change{% if workflow.pictures %}, as the pictures need it{% endif %}, with what one must click or press
  there. Then what shows only in the whole app.
- `## Last fixes`: the commits after the last sweep, and what each had to fix. No reviewer has read them.
- `## Open points`: everything that is left, such as a defect outside your story, a finding that you did not fix, or a
  question. Give each point all of these fields, because the loop sorts by them:
  - **What:** what is wrong, in one sentence.
  - **Where:** file and symbol.
  - **Evidence:** what you saw or read, and which of the two it was.
  - **Severity:** `high` (intolerable), `medium` (tolerable) or `low` (cosmetic or negligible).
  - **Origin:** `before` when it was there at your baseline too, else `run`.
  - **Fix:** the one fix that you recommend, and each building block that it adds to the code. When you have tried it, add
    the code that worked. Where only the user can choose, because the choice changes the product or a written rule,
    write **For the user:** instead, with the question and your pick.

Your report names the status, the path of the result file, the commits, and the process id of anything that you could not
stop.
