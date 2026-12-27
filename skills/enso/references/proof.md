# Asked and proven

The user no longer reads all the code. Your table tells them what a story asked for, and what proves that it was built.

Read only, and only in this project{% if workflow.may_read %} and in {{ workflow.may_read | join(", ") }}{% endif %}: change no file, run no test, start no program and no agent.

1. Take each thing that the story asks for: every criterion by its ID, or in a story without criteria every requirement
   of its text, numbered by you. Take this list from the story, not from the result file.
2. For each one, find the code that does it and what proves it: a test that fails when the code no longer does what was
   asked. Open that test and read it. The result file tells you where to look. Its word is no proof.
3. Where the story asks for another check than a test, such as a search, do that check. Its result is the proof. For a
   test that had to fail before the change, the failure in the result file is enough.

Return one Markdown table for a reader who does not read the code. Your prompt gives the words for its headings and its
states in the language of the user. Write the rest in that language too:

| No. | Asked for | Proof | State |
| --- | --- | --- | --- |

- **Asked for:** one plain sentence: what happens for the user, or what the code now guarantees. No class names.
- **Proof:** what the test does and checks, in half a sentence, then its file and its name.
- **State** is one of these:
  - `built differently`: the code does something else than the story asks. Say what, and who decided it when the approved
    preview, the result file or the Notes say so.
  - `no proof`: the code does it, but no test would notice when it stops.
  - `partly`: the test proves less than the story asks. Say what is missing.
  - `by eye only`: only a look at the app can tell. Say where to look.
  - `proven`.

Sort the rows by their state, in this order. When the story can be read in two ways, say below the table which one was
built. Add nothing else: no praise, no other findings, no advice.
