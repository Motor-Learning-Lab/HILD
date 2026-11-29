# Agent instructions — HILD

## Purpose and authority

This repository develops HILD, a reusable **human-supervised development process** for AI-assisted scientific software. Its essential requirements concern researcher authority, inspectable agreements and changes, evidence-based review and durable understanding; GitHub/skills/hooks provide the current reference implementation.

This root `AGENTS.md` governs work **on HILD itself**. It is not a file that `hild-integrate` copies into host repositories: an existing project's agent instructions remain authoritative, with a proposed pointer to its locally installed HILD process.

**Read [the HILD process](HILD/process.md) first.** It says how we work, and its map says when to read each topic file in [`HILD/process/`](HILD/process/): scope issues, review, Git, the plan and journal, decision records, the understanding map, installation and writing skills. Do not copy or reinterpret those rules here.

The original working process is in [MotorAdpatationSBI](https://github.com/opherdonchin/MotorAdpatationSBI/blob/main/docs/process.md); relevant history is [issue #5](https://github.com/opherdonchin/MotorAdpatationSBI/issues/5), [PR #6](https://github.com/opherdonchin/MotorAdpatationSBI/pull/6), [PR #7](https://github.com/opherdonchin/MotorAdpatationSBI/pull/7). Preserve its actual decisions and documented subsequent changes. Do not turn HILD into a generic checklist.

## Current project

- [Plan](HILD/plan.md): current state and next steps.
- [Decision records](HILD/decisions/): choices, alternatives, consequences.
- [Journal](HILD/journal/): milestone history.
- [Scope #1](https://github.com/Motor-Learning-Lab/HILD/issues/1): first approved scope, divided into foundation and bootstrap PRs.

Develop HILD **using HILD**. Keep changes small, reviewable, reversible, and on branches with draft PRs. No unapproved scope expansion and no merge without the human reviewer.

## HILD skills

HILD's procedures are skills in [`.agents/skills/`](.agents/skills/). Read the listed file when its purpose fits the request; agents that discover skills natively may use them directly. Claude Code finds the skills only through this index. That is intended ([decision 0009](HILD/decisions/0009-claude-skills-via-agents-md.md)): they are not native Claude Code skills, so there are no `/hild-*` commands; ask for a skill by name.

- `hild-orient` ([SKILL.md](.agents/skills/hild-orient/SKILL.md)): start-of-session orientation, or "where does the project stand?".
- `hild-scope` ([SKILL.md](.agents/skills/hild-scope/SKILL.md)): agree a scope before nontrivial work, or begin onboarding.
- `hild-explain` ([SKILL.md](.agents/skills/hild-explain/SKILL.md)): write and update a PR's explanation, from opening a draft PR through review.
- `hild-journal` ([SKILL.md](.agents/skills/hild-journal/SKILL.md)): record a milestone and refresh the plan.
- `hild-understood` ([SKILL.md](.agents/skills/hild-understood/SKILL.md)): draft or update understanding-map pages, or record what the researcher understands.
- `hild-digest` ([SKILL.md](.agents/skills/hild-digest/SKILL.md)): audit how understandable the repository is and propose a cleanup.
- `hild-integrate` ([SKILL.md](.agents/skills/hild-integrate/SKILL.md)): add HILD to a repository, install or upgrade it, or compare an installation with upstream.

## Project-specific guidance

- Favor minimal, explicit procedures over abstractions or complex automation.
- Do not modify or reorganize MotorAdpatationSBI as part of building HILD.
- An initial integration assessment is read-only, including GitHub state; do not run unknown scripts or hooks while assessing.
- Distinguish agreed design, proposals, implemented behavior, tests and outstanding questions.
- No claims that unported skills, integrations or hooks work; verify them when they exist.
- Skills and agent configurations live where agents discover them; keep authoritative policy and project knowledge at their recorded homes.
- Test repositories used to validate HILD are disposable. Before deleting one, copy its evidence into a comment on the HILD scope issue the test served: the scope issue and PR text with their comments, the list of changed files, generated files, wiki pages, and any exported conversation. HILD's documents link to that comment, never into the test repository. A PR that completes the scope summarizes the evidence and links to the comment.
