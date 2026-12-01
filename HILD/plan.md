# HILD plan

The living plan records goals, current state and next steps. History is in Git and the [journal](journal/); the latest entry is [2026-12-02](journal/2026-12-02.md).

## Goals

1. Develop HILD using its own human-supervised development process.
2. Provide a reusable first-time installation with clear authority, agent selection and mechanical verification.
3. Validate the installed process through genuine human-agent onboarding in a fresh repository.
4. Later, preserve and reconcile existing installations and project knowledge, beginning with MotorAdpatationSBI.

## Current state — 2026-12-02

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
- **Scope [#18](https://github.com/Motor-Learning-Lab/HILD/issues/18) (tighten the skills):** PR A ([#31](https://github.com/Motor-Learning-Lab/HILD/pull/31)), PR B, the `hild-scope` rewrite ([#32](https://github.com/Motor-Learning-Lab/HILD/pull/32)), and the `hild-integrate` rewrite ([#41](https://github.com/Motor-Learning-Lab/HILD/pull/41), merged as [`52e30f6`](https://github.com/Motor-Learning-Lab/HILD/commit/52e30f6590285e110babafddaf242f0e1624c9fe)) are on `main`. Decisions 0005, 0010 and 0011 are `Accepted`; 0003 carries a successor notice. The merge-settings step and the index wording are **not yet tested live**. [PR #44](https://github.com/Motor-Learning-Lab/HILD/pull/44) (`hild-orient`, `hild-journal`, `hild-understood`, `hild-digest`) is merged as [`0fc644f`](https://github.com/Motor-Learning-Lab/HILD/commit/0fc644fb743c22cc43251f093bc58397d43623c7). The last skill PR, [#43](https://github.com/Motor-Learning-Lab/HILD/pull/43) (`hild-explain`), is merged as [`c8bc912`](https://github.com/Motor-Learning-Lab/HILD/commit/c8bc912). The template cleanup, [PR #56](https://github.com/Motor-Learning-Lab/HILD/pull/56), is merged as [`1338ab5`](https://github.com/Motor-Learning-Lab/HILD/commit/1338ab5). The [check against *Done when*](https://github.com/Motor-Learning-Lab/HILD/issues/18#issuecomment-7278773680) is posted. It found one copied rule, which [PR #57](https://github.com/Motor-Learning-Lab/HILD/pull/57) removed in [`2b3dee7`](https://github.com/Motor-Learning-Lab/HILD/commit/2b3dee75b855a99a8c08c7e1a3a65086fd598eb7). Before #18 can close, the researcher still needs to read the resource page and say whether the audit, skill and live-session results are enough.
- **Scope [#33](https://github.com/Motor-Learning-Lab/HILD/issues/33) (process spine) is complete.** The researcher merged [PR #40](https://github.com/Motor-Learning-Lab/HILD/pull/40) as [`f44681b`](https://github.com/Motor-Learning-Lab/HILD/commit/f44681b). `HILD/process.md` is now an eight-section spine that every session reads, with eight topic files in `HILD/process/`, under decisions 0012 and 0013 (both `Accepted`). New installations import the spine in Claude Code. The wiki concept pages that described the old text have since been revised (scope #20 below).
- **Scope [#20](https://github.com/Motor-Learning-Lab/HILD/issues/20) (understanding map):** the six concept pages that described the old `process.md` are revised against the spine and topic files (wiki `714c482`; see the [Status board](https://github.com/Motor-Learning-Lab/HILD/wiki/Status-board)). The researcher has confirmed `Concept-durable-state` as understood. Of the other five, Concept-scope-agreements and Concept-review-and-acceptance are now `needs-review` after PR #55. All five are awaiting the researcher's reading. The installation page was also updated for `main` at `3bb0942` (wiki `ee249d3`), and the researcher has confirmed it as understood. Code and skill pages are next.
- **Scope [#45](https://github.com/Motor-Learning-Lab/HILD/issues/45) is complete** ([PR #51](https://github.com/Motor-Learning-Lab/HILD/pull/51), merged as [`264f4b2`](https://github.com/Motor-Learning-Lab/HILD/commit/264f4b2)). It also closed #38. Issue #47 is fixed ([PR #50](https://github.com/Motor-Learning-Lab/HILD/pull/50), [`f3ef05c`](https://github.com/Motor-Learning-Lab/HILD/commit/f3ef05c)), but the fix has not been run in Copilot.
- **Scope [#42](https://github.com/Motor-Learning-Lab/HILD/issues/42) is complete** ([PR #52](https://github.com/Motor-Learning-Lab/HILD/pull/52), merged as [`3bb0942`](https://github.com/Motor-Learning-Lab/HILD/commit/3bb0942)). [PR #55](https://github.com/Motor-Learning-Lab/HILD/pull/55) corrected decision 0014's status line.
- **Scope [#48](https://github.com/Motor-Learning-Lab/HILD/issues/48) is complete, except for its wiki pages** ([PR #55](https://github.com/Motor-Learning-Lab/HILD/pull/55), merged as [`cf80d5e`](https://github.com/Motor-Learning-Lab/HILD/commit/cf80d5e)). The merge closed #48 and #15 and accepted decision 0015. Concept-scope-agreements and Concept-review-and-acceptance are marked `needs-review`. The researcher has not decided whether to update them.
- **Approved, not started:** scope [#53](https://github.com/Motor-Learning-Lab/HILD/issues/53) (scripted tests of the three agents on this machine); scope [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16) (branch agreements) with its [amendment](https://github.com/Motor-Learning-Lab/HILD/issues/16#issuecomment-7273459652) on shared branches, merge commits, merge settings and what GitHub can enforce; and scope [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49) (which work HILD covers, agent permissions, and not working around restrictions, for [#17](https://github.com/Motor-Learning-Lab/HILD/issues/17)). #16 must first be checked against the current process. Until its decision is accepted and the settings change is agreed, each scope uses its own PR.
- **Waiting for the researcher, before #49's PR A** ([details](https://github.com/Motor-Learning-Lab/HILD/issues/49#issuecomment-7278759614)): the exceptions file's new name, and what "results" means. The researcher decided that coverage uses paths only, and that the file will not be called `.ignore`. The agent recommends `HILD/not-covered.txt`.
- **Known bug, not fixed:** if a write is interrupted, the installer can leave a partial file behind and crash during cleanup ([#54](https://github.com/Motor-Learning-Lab/HILD/issues/54)).
- **Codex and Copilot orientation is untested.** On 2026-11-30 the researcher replaced the earlier decision not to test it. Approved scope #53 will test it. Codex and Copilot sessions start only after the researcher has heard what was found about charges and agreed.
- Decision [0004](decisions/0004-selectable-agent-integrations.md) still says `Proposed`.

## Next steps

The researcher approved this order on 2026-11-30. It replaces the earlier order.

1. **[#18](https://github.com/Motor-Learning-Lab/HILD/issues/18):** the researcher reviews the [final check](https://github.com/Motor-Learning-Lab/HILD/issues/18#issuecomment-7278773680) and resource page. The topic files are reworded only when other work changes them.
2. **Scope [#53](https://github.com/Motor-Learning-Lab/HILD/issues/53):** scripted agent tests.
3. **Scope [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16),** as amended. Its first step is a check against the current process.
4. **Scope [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49):** PR A (coverage), then PR B (permissions). PR A first needs the file's name and the meaning of "results" ([details](https://github.com/Motor-Learning-Lab/HILD/issues/49#issuecomment-7278759614)).
5. **Scope [#20](https://github.com/Motor-Learning-Lab/HILD/issues/20):** write the code and skill pages once the code and skills have settled. The researcher can read the concept pages at any time (see the [Status board](https://github.com/Motor-Learning-Lab/HILD/wiki/Status-board)).
6. **Later:** check scope [#19](https://github.com/Motor-Learning-Lab/HILD/issues/19) against its *Done when* list, review the `Proposed` status of decision 0004, and settle CI for integration branches under scope #16.

## Deliberately deferred

- Integrating with an existing wiki or relocating existing authoritative research documents.
- Upgrades and three-way reconciliation of locally modified HILD installations.
- Migrating MotorAdpatationSBI or retrospectively changing its history.
- Claiming native Claude/Codex/Copilot hook behavior without an actual supported agent test.
