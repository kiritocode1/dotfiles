# Commit early, never push

I delete a lot: files, worktrees, whole rewrites. An uncommitted change is lost with them. Commit as
soon as a piece of work holds together, so every step can be recovered from git.

- Commit after each change that works on its own: a fix, a new function, a passing test, a rule
  edit. Do not wait for the end of the task. Many small commits beat one large one.
- Always commit before anything that throws work away: deleting or overwriting files, a rewrite,
  `git restore`, removing a worktree, or switching branches.
- Commit before you end your turn if your changes are still uncommitted.
- Commit on the current branch, worktrees included. On the default branch, commit there when the
  change adds or fixes something. When the change is destructive, such as deleting files, replacing
  working code or a large rewrite, create a branch first with `git switch -c <short-name>` and
  commit there.
- Stage only the files you changed, by path. No `git add -A` or `git add .`. Leave my uncommitted
  changes in other files alone.
- Never commit secrets: `.env` files, keys, tokens, `settings.local.json`.
- Never push unless I ask.
- Never rewrite history to tidy up: no amend, squash, rebase or reset that drops commits, unless I
  ask. Every commit must stay recoverable.
- Write a short message that says what changed. No attribution trailer.
- If the folder is not a git repository, do not run `git init`. Tell me once.
