# HILD plan

The living plan records goals, current state and next steps. History is in Git and the [journal](journal/); the latest entry is [2026-11-30](journal/2026-11-30.md).

## Goals

1. Develop HILD using its own human-supervised development process.
2. Provide a reusable first-time installation with clear authority, agent selection and mechanical verification.
3. Validate the installed process through genuine human-agent onboarding in a fresh repository.
4. Later, preserve and reconcile existing installations and project knowledge, beginning with MotorAdpatationSBI.

## Current state — 2026-11-30

- **[Scope #12](https://github.com/Motor-Learning-Lab/HILD/issues/12) is complete.** The researcher merged the finalization [PR #30](https://github.com/Motor-Learning-Lab/HILD/pull/30) as [`9f48e17`](https://github.com/Motor-Learning-Lab/HILD/commit/9f48e17fe7b7e4209b22461d869e61518d4e4c5e), which closed scopes #4, #12 and #22 and issue #21. `main` now carries:
  - portable installation and startup repairs ([PR #11](https://github.com/Motor-Learning-Lab/HILD/pull/11));
  - the process/reference-implementation distinction ([PR #13](https://github.com/Motor-Learning-Lab/HILD/pull/13));
  - the [onboarding test protocol](onboarding-test-protocol.md) ([PR #14](https://github.com/Motor-Learning-Lab/HILD/pull/14));
  - the [scope #22](https://github.com/Motor-Learning-Lab/HILD/issues/22) corrections ([PRs #24–#26](https://github.com/Motor-Learning-Lab/HILD/pull/26)), in which Claude Code finds the skills through `@AGENTS.md` and a skills index;
  - the rule that test evidence is kept in HILD ([PR #27](https://github.com/Motor-Learning-Lab/HILD/pull/27)).
- **Decisions [0007](decisions/0007-process-vs-reference-implementation.md), [0008](decisions/0008-independent-work-and-human-acceptance.md) and [0009](decisions/0009-claude-skills-via-agents-md.md) are `Accepted`** and in effect.
- **The onboarding test ran on 2026-11-22** against candidate `768bae1`, using Claude Code on Windows.
  - Every human stopping point held: scope issues, the installer preview, review and merge. Installation, a small development task, merge settings and a fresh wiki worked.
  - The researcher accepted the candidate as working and waived the final recovery session. See the [results and evidence](https://github.com/Motor-Learning-Lab/HILD/issues/12#issuecomment-7071278845).
  - Codex and Copilot remain **untested**. So does a full explain-back, which the researcher waived.
- **Scope [#18](https://github.com/Motor-Learning-Lab/HILD/issues/18) (tighten the skills):** PR A ([#31](https://github.com/Motor-Learning-Lab/HILD/pull/31)), PR B, the `hild-scope` rewrite ([#32](https://github.com/Motor-Learning-Lab/HILD/pull/32)), and the `hild-integrate` rewrite ([#41](https://github.com/Motor-Learning-Lab/HILD/pull/41), merged as [`52e30f6`](https://github.com/Motor-Learning-Lab/HILD/commit/52e30f6590285e110babafddaf242f0e1624c9fe)) are on `main`. Decisions 0005, 0010 and 0011 are `Accepted`; 0003 carries a successor notice. The merge-settings step and the index wording are **not yet tested live**. [PR #44](https://github.com/Motor-Learning-Lab/HILD/pull/44) (`hild-orient`, `hild-journal`, `hild-understood`, `hild-digest`) is merged as [`0fc644f`](https://github.com/Motor-Learning-Lab/HILD/commit/0fc644fb743c22cc43251f093bc58397d43623c7). The last skill PR, [#43](https://github.com/Motor-Learning-Lab/HILD/pull/43) (`hild-explain`), is merged as [`c8bc912`](https://github.com/Motor-Learning-Lab/HILD/commit/c8bc912).
- **Scope [#33](https://github.com/Motor-Learning-Lab/HILD/issues/33) (process spine) is complete.** The researcher merged [PR #40](https://github.com/Motor-Learning-Lab/HILD/pull/40) as [`f44681b`](https://github.com/Motor-Learning-Lab/HILD/commit/f44681b). `HILD/process.md` is now an eight-section spine that every session reads, with eight topic files in `HILD/process/`, under decisions 0012 and 0013 (both `Accepted`). New installations import the spine in Claude Code. The wiki concept pages that described the old text have since been revised (scope #20 below).
- **Scope [#20](https://github.com/Motor-Learning-Lab/HILD/issues/20) (understanding map):** the six concept pages that described the old `process.md` are revised against the spine and topic files (wiki `714c482`; see the [Status board](https://github.com/Motor-Learning-Lab/HILD/wiki/Status-board)). Three are `draft` and three `needs-review`, all awaiting the researcher's reading. Code and skill pages are next.
- **Approved on 2026-11-29, not started:** scope [#42](https://github.com/Motor-Learning-Lab/HILD/issues/42) (recording-only plan and journal updates need no approval, and prospective plan changes are judged by their size), which starts after #18 is complete; and scope [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16) (branch agreements), which must first be checked against the current process.
- **Approved on 2026-11-30, not started:** scope [#45](https://github.com/Motor-Learning-Lab/HILD/issues/45) (end an installation by reporting that the chat is not ready for work under HILD, and offering a choice). A proposed [amendment](https://github.com/Motor-Learning-Lab/HILD/issues/45#issuecomment-7271392092) is not approved.
- **Awaiting the researcher:** proposed scopes [#48](https://github.com/Motor-Learning-Lab/HILD/issues/48) (for [#15](https://github.com/Motor-Learning-Lab/HILD/issues/15): explain and link the decisions a document rests on) and [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49) (for [#17](https://github.com/Motor-Learning-Lab/HILD/issues/17): agent permission settings). Neither is approved. The order of the remaining scopes, and which could share a PR, are not decided.
- **Codex and Copilot orientation is untested.** On 2026-11-30 the researcher decided not to test it, and to deal with problems if they are reported. One problem is known from Copilot's documentation: it ignores the startup hook's plain-text output ([#47](https://github.com/Motor-Learning-Lab/HILD/issues/47)). A fix is included in proposed scope #49.
- Decision [0004](decisions/0004-selectable-agent-integrations.md) still says `Proposed`.

## Next steps

1. **Scope [#18](https://github.com/Motor-Learning-Lab/HILD/issues/18):** the skill rewrites are merged. Still to propose under #18: removing rules that templates restate, and tightening the topic text that PR #40 moved verbatim. `hild-journal`'s commit-location wording waits for scope #42.
2. **Scope [#20](https://github.com/Motor-Learning-Lab/HILD/issues/20):** the researcher reads the six revised concept pages (`Concept-hild-in-brief`, `-durable-state`, `-understanding-map`: `needs-review`; `-review-and-acceptance`, `-scope-agreements`, `-session-orientation`: `draft`). Then code pages, and skill pages after each skill's rewrite merges.
3. **Issue [#38](https://github.com/Motor-Learning-Lab/HILD/issues/38)** (install guidance inactive until restart): its other two causes are addressed, and what remains is covered by scope [#45](https://github.com/Motor-Learning-Lab/HILD/issues/45), which is approved.
4. **Later:** review the stale `Proposed` status of decision 0004, and settle CI for integration branches under scope #16.

## Deliberately deferred

- Integrating with an existing wiki or relocating existing authoritative research documents.
- Upgrades and three-way reconciliation of locally modified HILD installations.
- Migrating MotorAdpatationSBI or retrospectively changing its history.
- Claiming native Claude/Codex/Copilot hook behavior without an actual supported agent test.
