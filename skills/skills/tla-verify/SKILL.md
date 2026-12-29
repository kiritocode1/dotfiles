---
name: tla-verify
description: Formally verify a big change to TypeScript or Effect code with TLA-ts, in a background subagent that fixes the bugs it can prove. Use right after you merge a big pull request or land a big change on main in a TypeScript or Effect repo, or when the user says /tla-verify or asks to verify, model-check or TLA-ts a change.
---

# tla-verify

A big change just landed on `main`. A subagent tries hard to break the logic that changed, with
TLA-ts as the judge, and fixes on `main` what it can prove against the real code. You do not wait
for it.

Part 1 is for you, the agent that merged. Part 2 is for the subagent.

## Part 1: start the check and keep working

1. **Is it big?** Count changed lines in `.ts` and `.tsx` files between the old and new `main`,
   leaving out tests, `*.d.ts`, generated files, migrations and lockfiles:

   ```sh
   git diff --numstat OLD NEW -- '*.ts' '*.tsx' ':!*.test.*' ':!*.spec.*' ':!*.d.ts' ':!**/test/**' ':!**/tests/**'
   ```

   It is big at 300 or more changed lines, or when a merge touches 5 or more such files. When the
   user asks for a check by name, run it whatever the size. For a small change, skip it and say so
   in one line.

2. **Make a worktree** for the subagent, so your checkout and the user's stay untouched:

   ```sh
   git worktree add --detach ~/.cache/tla-verify/<repo>/<short-sha> NEW
   ```

3. **Start one background subagent** with your harness's own tool: in T3 Code `delegate_task`,
   in Claude Code the `Agent` tool with `run_in_background: true`, in Codex `spawn_agent`. Give it
   this brief, with the values filled in:

   ```text
   Read ~/.agents/skills/tla-verify/SKILL.md and follow Part 2.
   REPO=<worktree>  MAIN=<path of the user's checkout>  BASE=<OLD>  HEAD=<NEW>
   OUT=~/.local/state/tla-verify/<repo>/<short-sha>
   ```

4. **Keep working** on what you were doing. Do not wait or poll. When the subagent reports back,
   tell the user its result in two or three sentences, with the path to the report. If it moved
   `main`, say so. If it left a fix on a branch, say why.

## Part 2: the subagent

You check one change and fix what you prove. Nobody watches you, so be careful and be complete.

### 1. Learn the tool

Read `~/.agents/skills/tla/SKILL.md` in full and follow it. Then read these pages from
`https://tla-ts.com/llms.txt`: state and actions, invariants, types and bounds, separate models,
reading a failure, and limits. Do not work from memory. The rules change between versions. Run
TLA-ts pinned: `npx -y tla@0.0.36`. Use a newer version only after you read its changelog.

TLA-ts does not run `Effect.gen` or `Effect.fn` code. It reports a clean pass without running it
(aidenybai/tla-ts#3863). So model Effect code by hand in a separate model. Never check an Effect
file directly and call the result a pass.

### 2. Pick what to model

Run `git -C $REPO diff --stat $BASE $HEAD`, then read the changed TypeScript files in full. Pick
at most three parts where state lives across calls or requests can overlap: status changes on a
database row, money or counts, `Ref`, `Queue`, `Semaphore`, caches, locks, retries, idempotency
keys, invites and tokens, webhooks, state machines. Skip pure UI and styling.

If nothing in the change holds state, say so in the report and stop. That is a valid result.

### 3. Write the models

For each part, write `$REPO/tla/<name>.tla.ts`.

- Import pure functions from the real code when you can, so the model runs real logic.
- Model `Effect.gen` steps by hand. Every action names the file and line it stands for.
- Split an operation wherever another request can run in between: each database read and write,
  each `yield*` that leaves the process. Keep it as one action only where the code makes it atomic,
  such as a single SQL statement or a transaction.
- Take each rule from evidence: a test, a comment, a type, a schema constraint, a doc, or a name
  that plainly says it. Write down where each rule came from. Do not invent rules.
- Keep bounds small: two requests, two or three values. Put the boundary values of the code into
  the types as literals.

### 4. Check

Run `npx -y tla@0.0.36 $REPO/tla/<name>.tla.ts`. Keep the full output and the exit status.

A run is **incomplete**, not a pass, when any of these is true: exit 75 or 255; a line
`checks N of M` with N below M; any `calls no` line for an action you meant to check; states left
on the queue; or a search you stopped. Fix the model and run again, or report it as incomplete.

Never weaken a rule, narrow a type or add a constraint to make a run pass. Change a rule only when
the code or its requirements show the rule was wrong, and write down why.

### 5. Prove each violation against the real code

For every violation, map each step of the trace to the code. Then decide which kind it is:

- **Proven bug.** You wrote a test with the project's own test runner that follows the same steps
  against the real code, and it fails for the same reason. This is the only kind you may fix.
- **Model error.** The trace does something the real code cannot do. Fix the model, say what was
  wrong, and run it again.
- **Unproven.** You could not write that test, for example because it needs a database or service
  you cannot start. Report it with the trace. Do not fix it.

If the project's tests need a service such as Postgres, try to start it locally before you give up.

### 6. Fix proven bugs and land them on main

1. Fix the cause, not the symptom. Read the whole file first.
2. The regression test passes. The model passes with the same rules.
3. The project's type check and test suite pass. If tests already failed at `HEAD`, list them and
   show that you added no new failure.
4. Commit in `$REPO`: the model, the test and the fix, in one commit per bug. Write a plain
   message that says what broke and how. No `Co-Authored-By` trailer and no "Generated with" line.
5. Land it on `main`, and never push:
   - If `main` has moved past `$HEAD`, or the commits fail any check above, run
     `git -C $REPO branch -f tla/fix-<short-sha> HEAD` and stop there.
   - If a checkout has `main` checked out (`git -C $MAIN worktree list --porcelain`), run
     `git -C <that checkout> merge --ff-only <your HEAD>`. If it refuses because of local edits,
     use the `tla/fix-<short-sha>` branch instead.
   - Otherwise run `git -C $MAIN update-ref refs/heads/main <your HEAD> $HEAD`.
6. Remove the worktree only when the result is a pass or nothing to model. Otherwise keep it, so
   the models stay readable.

### 7. Report

Write `$OUT/report.md` in plain English, following `simple-english`. Start with one sentence that
says what happened. Then, for each part you modeled:

- What it models, with file and line links, and what the model leaves out.
- Each rule, and where it came from.
- The bounds, the command, the exit status and the number of distinct states.
- Each violation as numbered steps in plain words, its kind (proven bug, model error or unproven),
  and the test and commit for a proven bug.

End your turn with a short message to the agent that started you: the result in one sentence,
the commits and where they landed, and the report path.
