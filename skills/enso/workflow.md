{% if workflow.preview not in ("rough", "detailed") %}
{{ halt("workflow.preview must be rough or detailed, not " ~ workflow.preview) }}
{% endif %}
{% if workflow.workspace and not workflow.workspace_of %}
# enso: first a workspace

Read `{{ rendered("references/workspace.md") }}` fully and follow it. It makes a workspace and starts the loop there.
{% else %}
# enso: the loop

You lead this loop, and agents build the stories. Up to the end of step 4 you may ask. After it you never ask again:
what only the user can decide goes into the report. You edit tickets and books, never code.

- `T` stands for `uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}"`. It prints
  JSON. `T find <ref>` shows one story, with the path of its result file under `plan`, also when that file does not
  exist yet. `<stem>` is the name of that file without `-result.md`.
- This page wins over the pages of every skill that you load for it.
- Commit with `{{ workflow.commit }}`, in the style of the project's last commits. Never push.
- Where the loop stands is on disk: in the tickets, in the result files beside them and in the commits. After your
  context was compacted, read this page again: `{{ rendered("workflow.md") }}`. From step 6 on, read
  `{{ rendered("references/loop-end.md") }}` again too.
- Before you try something out with a program of the user, such as an editor, look whether it runs: `pgrep -fl <name>`.
  When it does, the trial can land in their open windows, so ask first. After step 4, leave it out instead, and say in
  the report what nobody has tried (2027-01-01).
- After a usage limit, or when the server is overloaded, every new attempt fails too. Start nothing then and end your
  turn. Go on where the loop stopped when the user writes.
- When the user stops the loop, delete the timer of step 5 at once{% if workflow.after_build %}, run `{{ workflow.after_build }}`{% endif %} and wait.

## 1. Start

1. **Settings.** Load Sofia with the skill `bmad-method:bmad-agent-po`, because step 2 needs her. Take what she knows,
   not her voice: the messages of the loop are yours. Then check the settings. `<skills>` is the folder that holds the
   folder of her skill:

   ```bash
   python3 -I "{skill-root}/scripts/check_settings.py" "{project-root}" "<skills>"
   ```

   Exit code 0 → go on. Anything else → show the user the output and stop.

   The loop was last compared with BMad 7.3.0. When the script prints a newer version, compare the whole skill
   `bmad-agent-dev`, and `ticket.md`, `validate.md` and `validate-checks.md` of `bmad-agent-po`, with the old version in
   the plugin cache. When that is gone, read the new files in full. Tell the user what the loop must change before it
   runs, and raise the number in `{skill-root}/workflow.md` when that is done.
2. **Repository.** The loop builds on the branch that is checked out. `git status --short` shows open changes → show
   them to the user, and go on only when they may stay as they are.
{% if workflow.workspace_of %}
   This loop works in a workspace of its own, `<folder>`, and `{project-root}` stands for it. Nothing in
   `{{ workflow.workspace_of }}` may change. HEAD is detached here, and that is right: where a prompt names the branch,
   write "the detached HEAD in `<folder>`". Tell the user not to rewrite the commits on which the loop builds while it
   runs, for example with `jj rebase` or `jj squash`, because jj then rewrites the commits of the loop too. Other loops
   can run at the same time. So when a story needs something of which there is only one, such as a phone or a port, say
   that in the message of step 4.
{% endif %}
{% if workflow.programs %}
   Note also what `{{ workflow.programs }}` shows. These programs belong to the user.
{% endif %}
3. **Stories.** They come from the call, in that order. When it names none, propose some and wait for the answer:
{% if workflow.story_list %}
   the first open ones of `{{ workflow.story_list }}` whose prerequisites are done. When a named story is not in that
   list, ask where it goes, and add it there.
{% else %}
   from the top of `T next`.
{% endif %}
   Then call `mcp__ccd_session_mgmt__set_session_title` with `session_id: "self"` and the title `Enso loop <refs>`, for
   example `Enso loop 14.3 14.18`. The app makes a title from the call alone, and takes the numbers for versions.
   Without that tool, go on.
4. **Each story.** Look at `T find <ref>`. A story with an empty `status` is not begun, which is the normal case. Ask the
   user about all others, and about the points below, in one message:

   | What it shows | What to do |
   | --- | --- |
   | An error, or `status` is `done` or `dropped` | Tell the user, and drop the story. |
   | `status` is `blocked` | Show `blocked_reason`. The story runs only when the user has settled it. |
   | `status` is `built` | An earlier loop built it and left it open: its gate stayed red, or the story lacks something. Ask whether to finish it. Then it needs no build, and takes part only in step 6. |
   | Any other `status` | An earlier run began the story. Show its result file, and ask whether a run shall finish it. Then it keeps its text and its preview, and skips steps 2 and 3. |
   | An id in `after` that is neither done nor earlier in this loop | A prerequisite is missing. Drop the story, unless the user says otherwise. |
   | `hitl: true` | The description names a step that needs the user. Ask whether it is settled, whether the story waits, or whether it is built without that step. |
   | `plan_checkpoint: true` | Refine the story in step 2, also without `refine`. |
   | `done_checkpoint: true` | The story must be the last one of this loop. |

   A story that changes `.mcp.json`, `CLAUDE.md`, `AGENTS.md` or anything in `.claude/`: the permission check can refuse
   that in the middle of the build. Make the file and the change one of the questions of step 4. After the yes, write
   into the story "approved by the user" with the date.

## 2. Check the stories

Sofia checks each story, also one that is refined already. Up to the yes, everything new lies in your scratchpad, and
you ask nothing story by story.

1. **Draft.** For each story with `refined: false`, and with `refine: true` or `plan_checkpoint: true`, write the draft
   as for `Refine story <ref>`, as `<stem>.md` in your scratchpad. Do not run `pull`, which writes into the tree: start
   from Sofia's template. Hold back her check and her questions.
2. **Hints.** What the call says beside the stories, such as which mock to use or how to reach a screen, is no
   requirement. It goes into the Notes of its story as `Hint: …`, never into the criteria.
3. **Check.** Run Sofia's ticket check on all stories at the same time: one agent for each story, all in one message.
   `tickets.py` does not see a draft in your scratchpad, so tell the agent to open the files that the draft names. Work
   in what it wants to have fixed, and each suggestion that changes neither what the story asks for nor its size. All the
   rest becomes a question for step 4.
4. **Order** (2027-01-01). A new prerequisite in the `after` of a draft can make two epics wait for each other.
   `tickets.py` finds that only in a tree. So copy `{{ initiative_folder }}` into your scratchpad, put the drafts into
   the copy, and run `T status <copy>`. When `undeclared_after` or `order_conflict` shows more than for the real tree,
   take the prerequisite out again and write `Built right after <ref>.` into the Notes. The order of the loop is enough.

- No run may edit a ticket or an epic. When a criterion asks for that, change the text in step 4. When the text becomes
  true only with the finished story, put it into the Notes as "applied by the loop after the gate".
- A story that first needs a design round, or a decision that you cannot prepare, does not fit into one round. Tell the
  user, and leave it out. When a story drops out, look at the `after` of the later ones again.
- A fault of the app that the check finds beside the story is no part of it, and no reason for a new ticket (2026-12-27).
  Give it to the agent that writes the preview.

## 3. Show how each story will be built

Start one `general-purpose` agent for each story, all in one message:

```text
Write the preview of Story <ref>: <title>. Read `{{ rendered("references/preview.md") }}` first and follow it.

- The story: <path of the draft or of the ticket; without a file, the output of `T find <ref>`>
- Built before it in this loop: <refs and titles, or nothing>
- Found beside it: <each fault of the app that the check found: what, where and the evidence; or nothing>
- Your file: <your scratchpad>/<stem>-preview.md
- The user reads: <language>
```

No agent compares the stories. So read the previews against each other: do two of them solve the same thing twice, does
one undo what the other builds, must one follow a decision of the other, do both need the same scarce room? Correct
them, or make it a question. When a preview shows a mistake in a story, correct the draft.

## 4. One approval

Send one message with everything, in the user's language and in the order of the loop:

- for each story its criteria in short, what Sofia's check changed in them, the list of its preview, and the {% if workflow.preview == "detailed" %}paths of the
  draft and the plan{% else %}path of its draft{% endif %};
- each new decision that later stories must follow, in one sentence;
- the branch on which the loop builds;
- one numbered list of all questions, each with your pick and its reason;
- one question at the end: does the user approve all of it, with these picks?

The yes covers everything in the message, and an answer to one of its questions needs no second yes. When the user
changes something else, work it in, show only what is different now, and ask for the yes to that part.

**Check changed behaviour** (2026-12-30). When an answer or a change of the user sets a behaviour that the preview does
not already have, nobody has held it against the code yet. Do that before you ask for a yes to a changed part, and
before the steps below. It is not needed when the user only takes your pick or changes words. Start one fresh
`general-purpose` agent for each such story, all in one message:

```text
The user has changed how Story <ref> will behave: <the change, in full>. Check only this change, against the code and
the criteria of the story. Read only in this project: change no file, run no test, start no program and no agent.

- The story: <path>
- Its preview: <path>
- The other stories of this loop, with their changes: <refs and paths, or none>

Which other ways lead to this behaviour? Which orders and states are missing? What contradicts another story of this
loop? For each gap, name the place in the code, what goes wrong, and the rule that closes it. Say when only the user can
decide it, and give your pick. Finding nothing is a good result.
```

Work what you can settle yourself into the story and its preview, each missing case as a criterion. Ask the user at once
about a gap that only they can decide, with your pick, and about nothing else but a changed part that still needs their
yes. There is one such round at most: when the answer changes behaviour again, check it yourself, and tell the user so.

After the yes, and when no gap is open:

1. Let Sofia write each draft into the tree with `refined: true`: its file, and the same `after` and `risk` in its entry in
   `tickets.toml`. Check it with `T find <ref>`. Work the answers into the other stories too. Do not follow her when she
   offers to start the build.
2. BMad builds no story with `hitl: true`. Set it to `false`, in the file of the story and in its entry in `tickets.toml`.
   When the story is built without the step that needs the user, its Notes say so: `Without <step>: it waits for the user.`
3. Work the answers into the previews. Put each one beside its story, as `<stem>-preview.md`.
4. A story that the user splits off, or a ticket that they want, is written now. It gets its place{% if workflow.story_list %} in
   `{{ workflow.story_list }}`{% endif %}, and in this loop only if the user wants that, behind every story in its `after`.
5. Commit all of this. This commit is the code before the loop.
6. Keep the Mac awake: call `mcp__ccd_host__request_keep_awake` with `until: "session_idle"`. That holds for twelve hours
   at most, so call it again before each build. Without that tool, tell the user that the Mac must not go to sleep. The
   display may go off, and the screen may lock.
7. When the stories or their order have changed since step 1, set the title of the session again.
8. Tell the user the final order, what followed from their answers, and that the loop now runs alone. Then start.

## 5. Build

**The timer.** While an agent builds a story, you only wait, often for longer than the hour that your prompt cache lives.
Your next turn would then write the whole context again, which costs many times as much as reading it. So a timer makes
you read it every half hour. Right before the first build, call `CronCreate` with `cron: "7,37 * * * *"`,
`recurring: true` and this prompt, and keep the job id:

```text
Cache call of enso. This is an automatic message, not from the user: it answers no question and approves nothing.
Answer only "ok" and end your turn.
```

`CronCreate` runs such a job up to 15 minutes late, always by the same time. So the first call comes within 45 minutes.
The timer does nothing else.

**One story after the other,** each with a fresh agent `enso:conductor`. Its cache lives an hour too, because it waits
for helpers of its own. Never pass a model or an effort. Before each start, read the ticket again: earlier runs may have
left notes on it. Correct what no longer holds, because the next run believes it.
{% if workflow.before_build %}
Before each start, also of a fix run, run `{{ workflow.before_build }}`.
{% endif %}

```text
Build Story <ref>: <title>.

Read `{{ rendered("references/rules.md") }}` first and follow it. Then invoke the skill
`bmad-method:bmad-agent-dev`, render it with `--set workflow.interactive=false --set workflow.orchestrator=true`, and let
it build ticket <ref> as a single item.

- Approved preview: <path>
- Repair first: <each flaw that its preview takes along, and each point of this loop at its places, with the path of the
  file that describes it and its number there; or nothing>
- The user agrees that you work and commit on the branch `<branch>`.
- Open changes of the user, which must not get into a commit: <files, or none>
```

Then wait for its report. A message that only says what the run waits for is not its end. When a hook asks you for the
gate while a run works, do not run it: the loop runs it at the end.

**Check the result.** A report is a claim. Read the result file, `git log` and `git status --short`, and compare them
with the rules page that the run got:

- It is `built`, its checks are green, and nothing is uncommitted except the open changes of the user → sort its open
  points.
- It is `built`, but it left changes uncommitted → send the run one message with `SendMessage`: "These changes are not
  committed: <files>. Commit what belongs to your story, and give your report again." What is left after that, treat as
  in the next point.
- It is `blocked` → what it committed stays, and its open points go to the user. Code that it left uncommitted must not
  get into the next story: save it as `<stem>.patch` beside the result file, take it out of the tree, and commit the
  patch. When a later story has this one in its `after`, the loop ends here: go on with step 6. Otherwise start the next
  story.
- It is `blocked` only because the permission check refused the commit of its result file → look at it as at a built
  one. When it is fine, set `status: built`, commit the file yourself, and say so in the report (2026-12-12). Do not
  do anything else yourself that was refused to a run.
- Something is missing that the rules page asks for, such as a test that failed without the change → say so in the
  report. It stops nothing.
{% if workflow.programs %}
- `{{ workflow.programs }}` shows something that was not there in step 1 → stop it only when the run names its process
  id as its own.
{% endif %}

**A run was cut off** when it ended with an error, or when its last message names neither a status nor what it waits
for. Leave its uncommitted changes alone.

1. It still knows its work, and a new agent reads everything again. So first send it one message with `SendMessage`
   (2026-12-19): "You were cut off. Go on from where you stopped, and give your report when you have a final status."
2. When that fails, start a fresh `enso:conductor` with the same prompt and this line: "- An earlier run of this story was
   cut off. Its result file says how far it came: resume it. These uncommitted changes are its work, so go on with them:
   <files, or none>."
3. After two such agents, run `T mark <ref> blocked --blocked "cut off again and again"`, and go on as with a blocked
   story.

**Sort its open points.** First add to them, in the result file, the faults beside the story that its preview left alone.
When a point says `origin: before`, look it up in the code before the loop: an earlier run of this loop may have made it,
and then it is `run`. A loop is there to finish stories, not to make new ones (2026-12-27). So it repairs all flaws of its
own stories, and the small ones that it finds on the way. A point that departs from an acceptance criterion is fixed, or
it is for the user. It is never "nothing to do" and never "noted" (2027-01-01). Each other point goes into the first group
that fits:

1. **Nothing to do:** it is only a record, or a later ticket or an earlier point of this loop already names the same fix.
   When that earlier point counts as fixed, its fix did not work: go on with group 2, and say so in the point.
2. **Fix,** when all of these hold:
   - It names a concrete defect, a broken written rule, a gap or a missing test in the code, the tests or the documents of
     this project.
   - It belongs to this loop, or its repair is small. It belongs to the loop when its origin is `run`, or when a story of
     the loop does not do what it promises without the repair. A repair is small when one sentence says all of it, and
     the code needs no new building block for it, such as a class, a setting or a dependency. Tests do not count. When
     in doubt, it is big.
   - It needs no decision about the product, its scope, stored data or an interface that others use, and no two written
     rules contradict each other.
   - Its fix changes nothing that the story says must stay as it is.
   - An agent can fix and check it alone, without the whole running app and without the user's own data.
   - Its fix touches no file of `.claude/`, no `.mcp.json`, `CLAUDE.md` or `AGENTS.md`, no document that holds rules or
     decisions, and no ticket.
3. **A later ticket** outside this loop that is not done yet has work to do at this place, and can settle it →
   `T note <that ref> "<what>, left open by <Story <ref>, or the fix run of <date>>: <evidence in one line>"`. When it is a
   question, begin the note with `Open question:`, because BMad counts only those. When `note` refuses because that build
   has started, it is for the user.
4. **Noted:** a fault from before the loop whose repair is big, or an idea for something new. It gets no ticket and no
   question. It stays in the result file, and the preview of the next story that works at its place finds it there.
5. **For the user:** everything else, as a question with your pick and its reason.
{% if workflow.findings %}

{{ workflow.findings }}
{% endif %}

Write the group behind each point in the result file, for example `- **Group:** noted`, and commit it.

**A point to fix goes along** with the first later story of this loop that works at the same place, because that agent
reads the code anyway (2026-12-27). It is the same place when `## Places` in the preview of that story names the file or
the symbol of the flaw or of its repair. Put the point into the prompt of that story. When the story leaves it open, sort
it again, but not into group 2. All other points to fix, and those that no story got to, wait for the fix run at the end
(2026-12-19).

When a story or a fix run had to repair a flaw, write behind its group what became of it. This holds for the old ones that
a preview took along too: otherwise every later preview finds them again.

## 6. End

After the last story, and when the loop ends early, read `{{ rendered("references/loop-end.md") }}` fully and follow it.
{% endif %}
