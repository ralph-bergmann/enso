# enso: the end of the loop

When no run has committed code, and no story came into this loop as `built`, delete the timer{% if workflow.after_build %}, run
`{{ workflow.after_build }}`{% endif %} and write only the report.

## 1. The second look

You and two kinds of agents look at what the runs built. Start all agents in one message.

{% if workflow.pictures %}
**Pictures.** The result files list what the user can see now. Take a picture of each of these places yourself, also of
those that a run has looked at, because a later story may have changed them again. When a run changed something visible
and lists nothing, the report says that nobody has looked at it.

{{ workflow.pictures }}

You only look: a place that is wrong becomes a point to sort. A question of taste is for the user, and so is what shows
only in the whole app. A picture that you cannot get counts as not looked at, never as passed.

{% endif %}
**Asked and proven** (2026-12-19). For each built story, start one `general-purpose` agent:

```text
Check whether Story <ref> was built as asked. Read `{{ rendered("references/proof.md") }}` first and follow it.

- The story: <its `story_file` in `T find <ref>`; without one, its entry in `epic_file`>
- Its approved preview: <path>
- Its result file: <path>
- The words for its table, in the user's language: <your translation of the four headings and the five states>
```

Look at every row yourself that is not `proven`, in the code and in the test. When the row is right, it becomes a point
to sort. When it is wrong, correct it. What the user decided to build differently is no point: the table names the
decision. A row `by eye only` is settled by a picture{% if workflow.app_check_list %}, or it becomes a point for the check in the app{% else %}, or it is for the user{% endif %}.

**The last fixes.** After its final sweep, BMad's developer fixes once more, and nobody reviews that. Each result file
names these commits. Start one `general-purpose` agent for all of them, unless there are none:

```text
Read these commits. Nobody has reviewed them yet. Read only in this project: change no file, run no test, start no
program and no agent.

<hash>: <story, and what the commit had to fix>

For each commit: does it fix what it had to, what else does it change, and which test fails without it? Report only a
defect that you can prove with its place in the code and what goes wrong for the user or the next developer. Finding
nothing is a good result.
```

Add every point of this section to the open points in the result file of its story, and sort it there as in step 5 of the
loop.

## 2. The fix run

One fix run works off all points to fix that no later story has repaired. When there are none, there is no fix run.

1. Write the points into `{{ initiative_folder }}/fix-run-<date>.md`, and commit the file. A second one on the same day
   gets a number behind the date, in its title too.

   ```markdown
   # Fix run of <date>: <Stories <refs>, or: the gate after Stories <refs>>

   Exactly these points. First check each one against the code. Fix it when it is real. Reject it, with the reason, when
   it is wrong or not worth the added code. Leave it open when only the user can decide, or when it is `before` and needs
   a new building block after all, such as a class or a setting. What else you notice is an open point, except a missing
   test or an untrue comment right beside one of these points: repair that too.

   ## FIX-01 <what is wrong, in one sentence>

   - From: <Story <ref>, or a picture, the proof, the reader or the first fix run at the end of the loop>
   - Where: <file and symbol>
   - Severity: <high, medium or low>
   - Origin: <before or run>
   - Evidence: <in full; for a picture the place, what it shows, and the rule it breaks>
   - Fix: <the one fix that the point recommends, and whether somebody has tried it>
   ```
2. Start a fresh `enso:conductor`, as in step 5 of the loop:

   ```text
   <The title of the file>.

   Read `{{ rendered("references/rules.md") }}` first and follow it. Then invoke the skill
   `bmad-method:bmad-agent-dev`, render it with
   `--set workflow.interactive=false --set workflow.orchestrator=false --set workflow.review=medium`, and let it build
   `<path of the file>` as a single item. This is no ticket and has no preview.

   - The user agrees that you work and commit on the branch `<branch>`.
   - Open changes of the user, which must not get into a commit: <files, or none>
   - Your result file must name what became of each FIX: fixed, rejected with the reason, or left open.
   ```

   Most fix runs are small, so the agent builds alone, and one fresh reviewer is enough (2026-12-19). But when a point is
   `medium` or `high`, and the entry `review` in `_bmad/custom/bmad-agent-dev.toml` is `high`, leave out
   `--set workflow.review=medium`: then the review goes as deep as that of a story. When a repair is big, set
   `workflow.orchestrator=true`, as for a story.
3. Check its result as in step 5 of the loop. It has no ticket, so there is nothing to mark. When it stays `blocked` or
   was cut off again and again, its points are for the user, and the loop goes on, because the stories themselves are
   done.
4. Read its whole diff yourself, because its last fix has no reviewer either. Bring the tables "asked and proven" up to
   date: which row has its proof now, and which one is no longer true? The second kind is a point to sort.
{% if workflow.pictures %}
5. Take the pictures again that belong to its points, and one of every other place that its result file lists.
{% endif %}

**A second fix run** (2026-12-27). Sort the points that the fix run left open, and what its diff{% if workflow.pictures %} or a picture{% endif %} showed.
When a point to fix is `medium` or `high` and its repair is small, start a second fix run in the same way, without
asking. The other points to fix with a small repair go along. There is no third one, and what a fix run for the gate or
for an answer of the user leaves open starts no run either. A point to fix that gets no run is `noted` when it is `low`
and departs from no acceptance criterion, and else for the user.

## 3. The gate

After the last change, run {% if workflow.after_build %}`{{ workflow.after_build }}`, and then {% endif %}the gate yourself, in the background and with a log in your scratchpad:

```bash
{{ workflow.gate }}
```

"In the background" means `run_in_background` of the Bash tool, never `&`, also not in a script (2026-12-30). A shell
without job control lets a program that it starts with `&`, and all its children, ignore SIGINT, so tests that send
Ctrl+C turn red. When a script needs something beside the gate, such as a measurement, that goes into the background,
and the gate stays in the foreground of the script.

Start a Monitor beside it that reports the end, and also when the log has not grown for 4 minutes, because a gate can
hang without ending (2026-12-23). Give the Monitor `timeout_ms: 1800000`, and start it again when it runs out before the
gate ends. A gate that hangs counts as red: stop it by its task id. Give the log of each run a new name, for example with
the time in it (2027-01-02). A Monitor that starts before the run has written anything otherwise reads the log of the run
before, and reports its result.
{% if workflow.gate_notes %}

{{ workflow.gate_notes }}
{% endif %}

**Red.** Most gates stop at their first failure. So look for all failures before you decide what comes next (2026-12-26),
also inside a red step: a test that stops at its first failure can hide a second one. When only tests that send a signal
are red, first check how the gate was started (2026-12-30). If it was with `&`, start it again without, before any fix
run.

Then start a fix run as in section 2. In its file, each failure is a point. "From" names the step of the gate and the
story that likely caused it. "Severity" is `low` when only a text, the format or a number is wrong, else `medium`.
"Evidence" has the error lines in full. Its prompt gets these lines too:

```text
- Repair the cause. Never lower a limit or a baseline, never add an exception, and never skip or weaken a test.
- Run each failing step of the gate again until it is green, also where the rules page forbids that step. Never run the
  whole gate.
- When you cannot repair one of the failures, keep the repairs of the others, make it an open point, and finish as
  `built`. Only then may its step stay red, and so may a step with a failure that the file tells you to leave alone.
```

After it, run the whole gate again in the same way, because a step that was green can be red now. When a step stays red
for the user, run the steps behind it on their own. At most two fix runs for the gate.

**Only the user can decide** some failures (2026-12-24, 2026-12-26): one needs what a rule forbids to an agent, such as a
lower baseline or an exception, or it needs a decision about the product that no story, rule or document answers. First
check whether a repair within the rules can end it, and put what you found into the question. No fix run helps there.
When other failures are left, a fix run still repairs those, and its file ends with a section "## Leave these alone" that
names the user's ones.

**Still red** after two fix runs, or because of what only the user can decide: the stories stay `built`, and you skip the
whole section 4. The failures go to the top of the report, with the stories that likely caused them. The report ends with
one question for all of them: the decisions, each with your pick and its reason, and whether you may repair the rest
yourself. After the yes you may change code, within the limits of a fix run and what the user has just decided. Carry it
out, commit it, keep the Mac awake as before, and run the gate again. When it is red again, look for all failures again,
and repair what you broke and what the user let you repair, at most twice (2026-12-26). Then do section 4, and write a
short message instead of a second report: what came of each answer, and what is left.

## 4. The books

Only after a green gate (2026-12-01), for every story that is `built`. One that lacks something it promised stays `built`
(2026-12-27): its table still has a row `built differently`, and the user has not decided that. For all others:

- `T mark <ref> done`.
{% if workflow.story_list %}
- Tick the story in `{{ workflow.story_list }}`, and every other item there that it settled.
{% endif %}
- A text that its Notes call "applied by the loop after the gate" goes into its file now.
- A line that a fix made untrue, such as how a criterion is checked, is corrected now.

Commit this, together with the files that the gate itself changed.
{% if workflow.last_steps %}

**The last steps of this project.** A failure goes into the report and stops nothing.

{{ workflow.last_steps }}
{% endif %}

## 5. The report

Delete the timer with `CronDelete`. `CronList` shows its id.
{% if workflow.app_check_list %}

**Points for the check in the app** come first, also when the gate is red. Add a section to `{{ workflow.app_check_list }}`
for each story, and one for the fix runs. A point is a case that shows only in the whole app, and that no test and no
picture has shown. Without such a case there is no section. Never start that check yourself: it takes the user's screen
(2026-12-21). Commit the file.

```markdown
## <ref> <title>

- [ ] <Where, what to do, and what must happen, in the words of a user. Somebody without this session must understand it.>
```
{% endif %}

Then report in the user's language, and send the pictures as files. Begin with the result in one sentence, and with how
many points wait for the user. Then one block for each story:

- its status and its commits, and its size. The baseline stands in its result file:

  ```bash
  git diff --shortstat <baseline>..<last commit>{% if workflow.size_paths %} -- {{ workflow.size_paths }}{% endif %}

  ```
- the table "asked and proven", with the rows first that are not `proven`. A blocked story has none;
- its pictures, or why there are none;
- what differs from the approved preview, and each decision that came up during the build;
- how many open points were fixed, rejected, noted or left to the user, and for each one that went to a later ticket the
  number of that ticket;
- numbers that the checks of this project ask a run to record;
- what the result lacks that the rules page asks for.

Then the whole loop:

- the points that a later story repaired, and the fix runs with their commits and sizes;
- the gate: green or red, how long it took, and which baselines it changed;
{% if workflow.last_steps %}
- the last steps of the project, and what failed there;
{% endif %}
- an epic whose last ticket is done now: propose `bmad-method:bmad-retrospective`.

**Look each fault up in the code before you describe it** (2026-12-27), in every part of the report, because a run can
have described it wrongly. Two or three sentences are enough: what the user does, what happens then, and which part of
that somebody has seen, in a test or in the running app, and which part is only read in the code.

Then one list of everything that waits for the user, the worst first, and faults in the app before everything else. Only
the failures of a red gate stand above it. These belong here too: a story that lacks something, a step that a story left
out for the user, each decision that is still `proposed`, and each ticket from step 4 that still has a question. Merge
what asks for the same action. For each point give the reason and your pick.

**New tickets** (2026-12-27). After a loop, fewer stories must be open than before it. So propose a ticket only for each
noted point that is `high`, and for one that is `medium`: the one that harms the user most. Give it a title, and one
sentence on what must happen. Never write a ticket on your own (2026-12-01). Name the other noted points in one line each.
Then say how many tickets were open before the loop and how many are open now: `T status` lists all, and open are those
that are neither `done` nor `dropped`.

**What the next loop can do better** (2026-12-30). Propose only what something in this loop has shown, and say what that
was. Finding nothing is a good result. Change nothing before the yes of the user.

- For this project: the setting in `_bmad/custom/enso.toml`, with its new text. For each failure of the gate, that is
  the check that would have found it during the build.
- For enso itself: what holds in every project. The user takes it into the repository of enso, so write it so that
  somebody without this session understands it.
{% if workflow.app_check_list %}

End with the number of points in `{{ workflow.app_check_list }}`, and with the command that checks them, if the project
has one.
{% endif %}

{% if workflow.workspace_of %}
**The workspace.** When the gate is green, the last question of the report is whether you bring this work back into
`{{ workflow.workspace_of }}` and then delete the workspace. After the yes, carry out the other answers first. Then read
`{{ rendered("references/workspace.md") }}` and follow it. After a no, or while the gate is red, everything stays, and you
say in which folder. The user can ask for it later.

{% endif %}
When the user answers, carry the answers out and commit them: a note on a ticket, a ticket that they want, a setting. A
repair that they have decided is no new story (2026-12-27): do it now, with a fix run as in section 2, and then the gate
and section 4 again. A story that stayed `built` after a green gate is `done` when its repair is in, or when the user
accepts it as it is. Write what became of a point behind its group in the result file. For a proposed decision, set the
status of its page to `accepted` or `rejected`, and bring its line in the index up to date. A changed setting holds from
the next loop on.
