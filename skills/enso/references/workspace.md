{% if not workflow.workspace_of %}
# enso: a workspace for this loop

This project gives each loop a jj workspace of its own, so that several loops can run at the same time. That is an
experiment (2026-12-30). jj makes a git worktree for it, so git and BMad work there as everywhere. Only this page uses
jj.

1. **Is it there already?** `jj -R "{project-root}" workspace list` shows all workspaces with their folders. The name
   of a loop begins with `enso-`. When the current one is such a workspace, go on with step 7: `<folder>` is
   `{project-root}`, and `<main>` is the folder of the workspace `default`. Else `<main>` is `{project-root}`.
2. **Does it work here?** `<main>` must hold both `.jj` and `.git`, and `git check-ignore "{{ initiative_folder }}"`
   must print nothing, because a workspace lacks what git ignores. Else tell the user, and ask whether the loop runs
   without a workspace. Then run the first command again with `--set workflow.workspace=false`.
3. **Stories.** Their numbers become the name of the workspace. A story that is in the name of another workspace is
   built there: tell the user, and leave it out. When the call names none, propose some and wait for the answer:
{% if workflow.story_list %}
   the first open ones of `{{ workflow.story_list }}`.
{% else %}
   from the top of `uv run "{project-root}/_bmad/method/scripts/tickets.py" --project-root "{project-root}" next`.
{% endif %}
4. **Open changes.** The workspace starts at the last commit of `<main>`. When `jj -R "<main>" status` shows changes,
   they will be missing there. Show them to the user, and go on only when that is right.
5. **Make it.** `<name>` is `enso-` and the stories, for example `enso-14.3-14.18`. `<folder>` is `<main>-<name>`.
   Always name the commit with `-r`: without it, jj starts at the last pushed one. The second command brings what git
   ignores of BMad.

   ```bash
   jj -R "<main>" workspace add "<folder>" --name "<name>" --colocate -r @-
   rsync -a --ignore-existing --exclude render/ "<main>/_bmad/" "<folder>/_bmad/"
   ```
6. **Enter it** with `EnterWorktree` and `path: "<folder>"`. When that fails, tell the user why, and ask whether the
   loop runs without a workspace, as in step 2. A new session in that folder is no way out, because a plugin with the
   scope `local` is not loaded there. Then fetch the packages as the README of the project says. The first build takes
   longer, because the build folders are missing too.
7. **Start the loop.** Run this command, with each other `--set` of the first one, and follow what it prints:

   ```bash
   uv run --no-cache "<folder>/_bmad/scripts/render_skill.py" --project-root "<folder>" --skill "{skill-root}" --require-version 2 --set "workflow.workspace_of=<main>"
   ```
{% else %}
# enso: bring the workspace back

The user has said yes to this. `<main>` is `{{ workflow.workspace_of }}`. `<name>` is the name of this workspace in
`jj workspace list`, and `<theirs>` the name of the one in `<main>`, mostly `default`. Up to step 4 you work here, so
`<main>` stays as it is until everything is green. Merge, and never rebase the commits of the loop: the result files
name their hashes. Never push.

1. **All committed?** `git status --short` must show nothing. Run `jj status` once, so that jj sees the commits of
   git.
2. **Has `<main>` moved?** This command prints a commit → no, go on with step 4. It prints nothing → yes.

   ```bash
   jj log --no-graph -r '<theirs>@- & ::@-' -T 'commit_id ++ "\n"'
   ```
3. **Merge here.** `jj resolve --list` shows the files with conflicts.

   ```bash
   jj new @- '<theirs>@-' -m "<message, in the style of the last commits>"
   ```

   - In the books, such as the story list, the tickets and the index of the decisions, keep what both sides did.
   - Two decisions have the same number → the one of this loop gets the next free one: in its file name, its title,
     the index, and wherever this loop names it.
   - In the code, both sides must still do what their stories promise. Read the stories of both. Ask the user what
     only they can decide.

   `jj new` closes the merge. Then `jj resolve --list -r @-` must find no conflict. Now run the gate as in section 3
   of `{{ rendered("references/loop-end.md") }}`, also when there was no conflict, because nobody has tested both
   sides together yet. When it is green, go back to step 2, because `<main>` may have moved again.
4. **Bring `<main>` up to it.** `<tip>` is what `jj log --no-graph -r @- -T commit_id` prints here. The first command
   shows the commit `<old>` on which the user works now, with its bookmarks. The second one puts their open changes on
   top of the loop. The third one is only for a bookmark that is at `<old>`. When there are several, ask which ones
   move.

   ```bash
   jj -R "<main>" log --no-graph -r @- -T 'commit_id ++ " " ++ local_bookmarks ++ "\n"'
   jj -R "<main>" rebase -s @ -d <tip>
   jj -R "<main>" bookmark move <bookmark> --to <tip>
   ```

   When the second one reports a conflict, an open change of the user meets the work of the loop. Show it to them.
   `jj -R "<main>" undo` takes the step back.
5. **Delete the workspace,** when `git -C "<main>" merge-base --is-ancestor <tip> HEAD` succeeds and
   `git status --short` still shows nothing here. First leave it with `ExitWorktree` and `action: "keep"`. When this
   session was started in the folder, it cannot leave: give the user the two commands instead. The folder must end
   with `<name>`. Without that ending, the second command would delete the project of the user.

   ```bash
   jj -R "{{ workflow.workspace_of }}" workspace forget "<name>"
   rm -r "{{ workflow.workspace_of }}-<name>"
   ```
6. Tell the user which bookmark is where now, what you decided in a conflict, and how the gate went.
{% endif %}
