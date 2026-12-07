# HILD plan

The living plan records goals, current state and next steps. History is in Git and the [journal](journal/); the latest entry is [2026-12-07](journal/2026-12-07.md).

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
- **Scope [#18](https://github.com/Motor-Learning-Lab/HILD/issues/18) (tighten the skills) is complete.** The researcher understood the [resource page](https://github.com/Motor-Learning-Lab/HILD/wiki/Resource-skill-authoring-guidance) and accepted the [final check](https://github.com/Motor-Learning-Lab/HILD/issues/18#issuecomment-7278773680), including its test limitations. PRs [#31](https://github.com/Motor-Learning-Lab/HILD/pull/31), [#32](https://github.com/Motor-Learning-Lab/HILD/pull/32), [#41](https://github.com/Motor-Learning-Lab/HILD/pull/41), [#43](https://github.com/Motor-Learning-Lab/HILD/pull/43), [#44](https://github.com/Motor-Learning-Lab/HILD/pull/44), [#56](https://github.com/Motor-Learning-Lab/HILD/pull/56) and [#57](https://github.com/Motor-Learning-Lab/HILD/pull/57) are merged. The merge-settings step and index wording remain untested live.
- **Scope [#33](https://github.com/Motor-Learning-Lab/HILD/issues/33) (process spine) is complete.** The researcher merged [PR #40](https://github.com/Motor-Learning-Lab/HILD/pull/40) as [`f44681b`](https://github.com/Motor-Learning-Lab/HILD/commit/f44681b). `HILD/process.md` is now an eight-section spine that every session reads, with eight topic files in `HILD/process/`, under decisions 0012 and 0013 (both `Accepted`). New installations import the spine in Claude Code. The wiki concept pages that described the old text have since been revised (scope #20 below).
- **Scope [#20](https://github.com/Motor-Learning-Lab/HILD/issues/20) (understanding map):** the six concept pages that described the old `process.md` are revised against the spine and topic files (wiki `714c482`; see the [Status board](https://github.com/Motor-Learning-Lab/HILD/wiki/Status-board)). The researcher has confirmed `Concept-durable-state` as understood. Of the other five, Concept-scope-agreements and Concept-review-and-acceptance are now `needs-review` after PR #55. All five are awaiting the researcher's reading. The installation page was also updated for `main` at `3bb0942` (wiki `ee249d3`), and the researcher has confirmed it as understood. Code and skill pages are next.
- **Scope [#45](https://github.com/Motor-Learning-Lab/HILD/issues/45) is complete** ([PR #51](https://github.com/Motor-Learning-Lab/HILD/pull/51), merged as [`264f4b2`](https://github.com/Motor-Learning-Lab/HILD/commit/264f4b2)). It also closed #38. Issue #47 is fixed ([PR #50](https://github.com/Motor-Learning-Lab/HILD/pull/50), [`f3ef05c`](https://github.com/Motor-Learning-Lab/HILD/commit/f3ef05c)), but the fix has not been run in Copilot.
- **Scope [#42](https://github.com/Motor-Learning-Lab/HILD/issues/42) is complete** ([PR #52](https://github.com/Motor-Learning-Lab/HILD/pull/52), merged as [`3bb0942`](https://github.com/Motor-Learning-Lab/HILD/commit/3bb0942)). [PR #55](https://github.com/Motor-Learning-Lab/HILD/pull/55) corrected decision 0014's status line.
- **Scope [#48](https://github.com/Motor-Learning-Lab/HILD/issues/48) is complete, except for its wiki pages** ([PR #55](https://github.com/Motor-Learning-Lab/HILD/pull/55), merged as [`cf80d5e`](https://github.com/Motor-Learning-Lab/HILD/commit/cf80d5e)). The merge closed #48 and #15 and accepted decision 0015. Concept-scope-agreements and Concept-review-and-acceptance are marked `needs-review`. The researcher has not decided whether to update them.
- **Approved, not started:** scope [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16) (branch agreements) with its [amendment](https://github.com/Motor-Learning-Lab/HILD/issues/16#issuecomment-7273459652) on shared branches, merge commits, merge settings and what GitHub can enforce; and scope [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49) (which work HILD covers, agent permissions, and not working around restrictions, for [#17](https://github.com/Motor-Learning-Lab/HILD/issues/17)). #16 must first be checked against the current process. Until its decision is accepted and the settings change is agreed, each scope uses its own PR.
- **Waiting for the researcher, before #49's PR A** ([details](https://github.com/Motor-Learning-Lab/HILD/issues/49#issuecomment-7278759614)): the exceptions file's new name, and what "results" means. The researcher decided that coverage uses paths only, and that the file will not be called `.ignore`. The agent recommends `HILD/not-covered.txt`.
- **Scope [#53](https://github.com/Motor-Learning-Lab/HILD/issues/53) is underway:** [draft PR #58](https://github.com/Motor-Learning-Lab/HILD/pull/58) prepares local fixtures and has a draft Codex adapter for two scenarios. On 2026-12-07, after the researcher agreed to Codex and Copilot sessions, one Codex attempt failed to initialize under the outer sandbox; two completed attempts produced an orientation and a scope proposal without changing fixture files or Git state. Project-local configuration was untrusted, hook behavior is unknown and neither result is a pass without human review. Three Codex sessions were reserved. Twenty-three mechanical checks pass without launching an agent. Codex installation and the Claude and Copilot adapters remain unimplemented; Claude's noninteractive mode skips the trust dialog and a scope-compliant approach remains to be established. Copilot sign-in and Claude's balance have not been tested. See the [journal](journal/2026-12-07.md).
- **Known bug, not fixed:** if a write is interrupted, the installer can leave a partial file behind and crash during cleanup ([#54](https://github.com/Motor-Learning-Lab/HILD/issues/54)).
- **Codex and Copilot orientation is not yet validated.** One Codex orientation returned in a fixture with project-local configuration untrusted; Copilot has not run. Approved scope #53 will test both; the researcher agreed to the sessions on 2026-12-07 after hearing the billing information.
- Decision [0004](decisions/0004-selectable-agent-integrations.md) still says `Proposed`.

## Next steps

The researcher approved this order on 2026-11-30. It replaces the earlier order.

1. **Scope [#53](https://github.com/Motor-Learning-Lab/HILD/issues/53):** scripted agent tests.
2. **Scope [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16),** as amended. Its first step is a check against the current process.
3. **Scope [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49):** PR A (coverage), then PR B (permissions). PR A first needs the file's name and the meaning of "results" ([details](https://github.com/Motor-Learning-Lab/HILD/issues/49#issuecomment-7278759614)).
4. **Scope [#20](https://github.com/Motor-Learning-Lab/HILD/issues/20):** write the code and skill pages once the code and skills have settled. The researcher can read the concept pages at any time (see the [Status board](https://github.com/Motor-Learning-Lab/HILD/wiki/Status-board)).
5. **Later:** check scope [#19](https://github.com/Motor-Learning-Lab/HILD/issues/19) against its *Done when* list, review the `Proposed` status of decision 0004, and settle CI for integration branches under scope #16.

## Deliberately deferred

- Integrating with an existing wiki or relocating existing authoritative research documents.
- Upgrades and three-way reconciliation of locally modified HILD installations.
- Migrating MotorAdpatationSBI or retrospectively changing its history.
- Claiming native Claude/Codex/Copilot hook behavior without an actual supported agent test.
