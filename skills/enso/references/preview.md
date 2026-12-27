# The preview of a story

The user approves how a story will be built before anybody builds it, and your preview is what they approve. The story
says what the change must do. You say with which parts, in which places, and what you decided yourself.

Read `{{ rendered("references/rules.md") }}` first. What it says about this project, its limits and its decisions holds for
you too. Then read the code that will change and the code that can be reused, far enough to name real symbols. Change no
file except your preview, run no build, and start no agents.

{% if workflow.preview == "detailed" %}
## The plan

Write your file in the language of the project's documents, at most two pages, with these sections in this order. Leave
out a section that has nothing to say.

1. **In short:** the approach in two or three sentences, and the best other approach with the reason against it.
2. **Your call:** each question for the user, with your pick and its reason.
3. **Building blocks:** a table with one row for each class, controller, provider, view model, widget, function, field or
   setting that the change touches: its name; new, changed or reused; what it does here; `path:line`. For a new one, say
   why nothing that exists fits.
4. **How it works:** numbered steps from what triggers the change to what the user sees, with the names from the table.
5. **Stored data and interfaces:** what changes in files, databases and calls, and what happens to old data.
6. **Decided by me:** what the story leaves open and you settled, why, and what it costs when you are wrong.
7. **New decisions:** see below.
8. **Hints:** each hint in the Notes of the story, and what you do with it.
9. **Steps:** the order of the work, and what can be checked after each step.
10. **Tests:** for each criterion the test, new or changed, and why it fails today.
11. **Left alone:** what you noticed and do not touch, and what cannot be checked.

Reply with the list below, in the language of the user.
{% else %}
Write the list below into your file, in the language of the project's documents. Reply with the same list in the
language of the user.
{% endif %}

## The list

About ten lines, in the words that a developer uses to tell a colleague:

1. One sentence: what somebody who uses the app will notice.
2. Three to six points: what changes and where, each with the name of the class, controller, provider or widget, and
   whether it is new, changed or reused.
3. "Decided by me:" what the story leaves open and you settled, each with its reason in half a sentence.
4. "New decision:" each decision that later stories must follow, as one sentence that starts with "We".
   `{{ rendered("references/decisions.md") }}` says which ones count. Most stories have none.
5. "Goes along:" each old flaw that the story repairs too, in one sentence. The last section says which ones.
6. "Your call:" each question that only the user can answer, with your pick and its reason.
7. The hints from the Notes of the story, and what you do with each.
8. The size: how many files, and about how many lines of code and of tests.

Leave out a point that has nothing to say. When the story is wrong or cannot be built as it is written, say that first.

Your reply may end with "For the story:". There belongs what the text of the story should say differently, for example a
criterion for something that you decided. Only the one who leads the loop reads it.

## Places, and old flaws there

Your file, but not your reply, gets a section `## Places`: each file that the change will touch or build on, with its
symbols, one per line. The loop compares it with the flaws that it finds later, so leave out none.

Then look for old flaws at these places. Your prompt names those that were found beside the story. Others are in the
result files of earlier stories: each open point there with the group `noted`. This command finds the files:

```bash
rg -l -F -e '<file name>' -e '<file name>' -g '*-result.md' '{{ initiative_folder }}'
```

Check each one against the code. When it is still real (2026-12-27):

- **Its repair is small** → it goes along. Small means that one sentence says all of it, and that the code needs no new
  building block for it, such as a class, a setting or a dependency. In your file, add the path of the file that
  describes it and its number there.
- **Its repair is big, and the story changes the same function or class** → ask under "Your call:" whether the story
  repairs it too, with the size of the repair and your pick.
- **Anything else** → leave it alone. When your prompt named it, write it in full under `## Left alone` in your file.
