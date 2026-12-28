# AGENTS.md hub section

Add this below the rest of a project's AGENTS.md when it starts using the hub, and replace every
`<…>`. The rest of AGENTS.md (commands, how we work, risk, hard rules) comes from the
`new-project` skill's template: `new-project/references/agents-md-template.md` in the skills folder.

````markdown
## Several tasks at once: hub and task sessions

Uses the `hub-workflow` skill. Nothing is pushed or deployed without the owner's go in their own
words.

- **Hub:** the "<Project> hub" session in the project folder, on `main`. It writes everything the
  owner says on the board first, then sorts, plans, opens task sessions, passes messages on and
  merges. It never does a task's work itself.
- **Task sessions:** one per change, each in its own worktree and branch, with an agent from
  `.claude/agents/`.
- **Board:** `.claude/hub/board.md`, with briefs in `.claude/hub/briefs/`, reports in
  `.claude/hub/reports/`, handoffs in `.claude/hub/handoffs/` and research in
  `.claude/hub/research/` (all git-ignored).
- **Map:** <link or path, signed <date>, journeys J1 to J<n> | none yet>. One per project, the source of
  truth until release: a changed rule is changed there first, and nobody makes another.
- **Merging:** low-risk work merges on passing checks. Hands-on work waits until the owner has tried
  it. Mapped features are built on `feature/<name>`, and the owner tries the whole feature once.
- **Asking:** only if it's hard to undo, costs money, reaches other people or changes what the product
  is. Otherwise pick the default and list it under "I chose".
- **Caps:** at most <3> tasks building at once, and at most <3> waiting for the owner to try.
- **Rebuildable:** `<build folder>`, cleared with `<clean command>`. The hub may clear it in unused worktrees without
  asking: <yes (owner, <date>) | no, ask each time>. <Or: none.> Only what one command remakes, never databases,
  screenshots or `.env`.
- **Hot files** (two tasks never edit these at once): `<file>`, `<file>`, `<file>`.
- **Hot resources** (one task at a time): <the simulator | the database on :5432 | none>.
- **Preview ports:** each task gets its own from <5101–5120>, bound to 127.0.0.1. <Or: one preview
  slot; replace another task's preview only when the owner says so.>

The hub merges one branch at a time, after its checks pass (low-risk) or after checking
the owner's "works" (hands-on). Pieces of a mapped feature go into `feature/<name>` instead, as the
skill describes:

```bash
git -C <worktree> rebase main
(cd <worktree> && <build> && <tests>)
git merge --ff-only <branch>
git worktree remove <worktree>        # plain, never --force
git branch -d <branch>
```

If the rebase conflicts in code the owner tried, the task resolves it and they try it again.

## Release

On the owner's go only: `<push command, e.g. git push origin main>`, then `<deploy steps>`.
Afterwards, check every live page and link yourself.
````
