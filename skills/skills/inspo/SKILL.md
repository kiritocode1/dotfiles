---
name: inspo
description: Save pasted links to the BLANK Inspiration database and source-controlled catalog with verified descriptions and retrieval checks. Use when the user pastes URLs to save, says "add this to the wall / registry / inspo", or asks for /inspo.
---

# inspo

Add the URLs the user just gave you (or, if they gave none, the ones they pasted
most recently in this conversation) to the BLANK Inspiration database and its
source-controlled catalog.

**Read the canonical instructions first and follow them exactly:**

```
/Users/blank/Desktop/CREATE/compronents/.claude/commands/inspo.md
```

That file is the single source of truth for this workflow. It lives in the repo
it edits, so it stays correct as the registry schema changes. Two notes when
reading it:

- Ignore the YAML frontmatter at the top. It is Claude Code command metadata and
  means nothing here.
- Where it refers to `$ARGUMENTS`, substitute the URLs the user gave you.

## The one thing that trips this up

This works on a fixed repo, `/Users/blank/Desktop/CREATE/compronents`, no matter
which repo you happen to be sitting in. The canonical file opens with a `cd` into
it. Do not skip that, do not rewrite its relative paths against your current
working directory, and never let its `git add` / `git commit` steps land in
whatever repo you were invoked from.
