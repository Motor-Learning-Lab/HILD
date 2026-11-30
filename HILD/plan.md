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
- **Ready for review:** [PR #51](https://github.com/Motor-Learning-Lab/HILD/pull/51) (scope [#45](https://github.com/Motor-Learning-Lab/HILD/issues/45), which also closes #38; [live test results and limits](https://github.com/Motor-Learning-Lab/HILD/issues/45#issuecomment-7272686715)) and [PR #50](https://github.com/Motor-Learning-Lab/HILD/pull/50) (the Copilot hook fix, [#47](https://github.com/Motor-Learning-Lab/HILD/issues/47)).
- **Approved, not started:** scopes [#42](https://github.com/Motor-Learning-Lab/HILD/issues/42) (recording updates) and [#48](https://github.com/Motor-Learning-Lab/HILD/issues/48) (explain and link the decisions a document rests on, for [#15](https://github.com/Motor-Learning-Lab/HILD/issues/15)), which will share a PR with #18's template cleanup; and [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16) (branch agreements), which must first be checked against the current process. #42 no longer waits for #18.
- **Under discussion, not approved:** scope [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49) (agent permission settings, for [#17](https://github.com/Motor-Learning-Lab/HILD/issues/17)). It must cover all three agents, and settle how to separate updates that HILD covers from those it does not, including what this means for squash merges ([options](https://github.com/Motor-Learning-Lab/HILD/issues/49#issuecomment-7272701564)). Whether to combine scopes on the #45 branch, and how to automate agent testing, are also not decided.
- **Codex and Copilot orientation is untested.** On 2026-11-30 the researcher decided not to test it for now. Later that day they said that #49 should make a good-faith effort for every agent, with testing if necessary. How much to test is under discussion. One problem is known from Copilot's documentation: it ignores the startup hook's plain-text output ([#47](https://github.com/Motor-Learning-Lab/HILD/issues/47)). [PR #50](https://github.com/Motor-Learning-Lab/HILD/pull/50) fixes this.
- Decision [0004](decisions/0004-selectable-agent-integrations.md) still says `Proposed`.

## Next steps

The researcher approved this order on 2026-11-30. Whether steps share a branch is not decided. Where #49 fits may change after the discussion.

1. **Scope [#45](https://github.com/Motor-Learning-Lab/HILD/issues/45):** the researcher reviews [PR #51](https://github.com/Motor-Learning-Lab/HILD/pull/51), and separately reviews [PR #50](https://github.com/Motor-Learning-Lab/HILD/pull/50).
2. **Scopes [#42](https://github.com/Motor-Learning-Lab/HILD/issues/42) and [#48](https://github.com/Motor-Learning-Lab/HILD/issues/48), and [#18](https://github.com/Motor-Learning-Lab/HILD/issues/18)'s template cleanup** (removing rules that the templates restate): one PR with a commit for each, split if it cannot be explained in one sitting. Then #18 is checked against its *Done when* list. The topic files are reworded only when other work changes them.
3. **Scope [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49):** discuss, revise and approve the scope before any work starts.
4. **Scope [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16):** check it against the current process. It also depends on the squash-merge question in #49.
5. **Scope [#20](https://github.com/Motor-Learning-Lab/HILD/issues/20):** write the code and skill pages once the code and skills have settled. The researcher can read the six revised concept pages at any time (see the [Status board](https://github.com/Motor-Learning-Lab/HILD/wiki/Status-board)).
6. **Later:** check scope [#19](https://github.com/Motor-Learning-Lab/HILD/issues/19) against its *Done when* list, review the `Proposed` status of decision 0004, and settle CI for integration branches under scope #16.

## Deliberately deferred

- Integrating with an existing wiki or relocating existing authoritative research documents.
- Upgrades and three-way reconciliation of locally modified HILD installations.
- Migrating MotorAdpatationSBI or retrospectively changing its history.
- Claiming native Claude/Codex/Copilot hook behavior without an actual supported agent test.
