# Plan and journal — HILD process topic

Part of the [HILD process](../process.md), which every session reads first.
Read this file before writing or updating the plan or a journal entry. What
each record is, and the milestones at which both are updated, are in the
process, [§5](../process.md#5-state-in-files).

## Plan — `HILD/plan.md` (default)

- **When to update:** at milestones, whenever a goal, the state, or the next steps
  change.
- **How:** rewrite in place; the old versions are in `main`'s history.
- **Recording or changing the plan?** State, completed steps and links to results
  are recording. Goals, the order or content of the next steps, and what is
  deferred are the prospective plan.

## Journal — `HILD/journal/YYYY-MM-DD.md` (default)

- One file per day; a second session on the same day adds a new
  `## Session N` section.
- **When to update:** at milestones. Each update adds to the current session's
  section, so the entry is always complete up to the last milestone.
- **Format:** [the journal-entry template](../templates/journal-entry.md).
- **When to read:** earlier entries when resuming a thread
  of work (search by topic).
- Entries are history: do not rewrite past entries except to fix errors, and say so.

## Where updates are committed

The principle is in the process, [§5](../process.md#5-state-in-files)
([decision 0014](https://github.com/Motor-Learning-Lab/HILD/blob/main/HILD/decisions/0014-recording-needs-no-approval.md)).

- **Recording:** commit and push to `main` at each milestone, and report it.
- **A small change to the prospective plan:** make it on `main` and report it. It
  needs no scope or PR of its own.
- **A change that arises while working on a PR** can be part of that PR without
  amending the scope. Consider a comment on the scope issue.
- **New intended work** needs a scope.
- **A mixed update** follows whichever rule its prospective part falls under.

No plan change requires a decision record by itself. Write one when future work
should be able to recover the choice and its reasons.

## Compaction

When context is compacted, hooks ask the summary to keep unrecorded milestones and remind
the agent to record them straight afterwards.
