# 0015 — Proposals and PR explanations say what they rest on

**Date:** 2026-11-30 · **Status:** Accepted on the researcher's merge of [PR #PRNUM](https://github.com/Motor-Learning-Lab/HILD/pull/PRNUM)

**Relationship to earlier decisions:** None of them changes. [Decision 0013](0013-narrow-spine-by-unprompted-need.md) determines where each part of this rule goes.

**Context:** [Scope #48](https://github.com/Motor-Learning-Lab/HILD/issues/48), from [proposal #15](https://github.com/Motor-Learning-Lab/HILD/issues/15). In [lecture-bot](https://github.com/opherdonchin/lecture-bot), a researcher could not follow a scope issue and a PR, because both assumed they remembered earlier decisions. The agent had followed HILD as written. HILD required links, but not an explanation of the background. Lecture-bot added [a rule for this](https://github.com/opherdonchin/lecture-bot/blob/0ff7e25339e8ca9e31553f8d5fce25e1c55641a4/HILD/process.md#L271-L284) in [PR #42](https://github.com/opherdonchin/lecture-bot/pull/42).

**Decision:**

1. **Agents never assume that the researcher remembers an earlier decision,** even one they made.
2. **Proposals, such as scope issues, and PR explanations have a *What this rests on* section.** It explains how the background fits together and links to its sources. It also says what is missing. If that is the record of a consequential decision, it proposes one.
3. **A PR links to its scope issue's section** and adds only what the change itself relies on.
4. **The section is in proportion to the work,** and is left out when there is nothing to put in it.

**Why:** links let a reader find each source, but do not explain how the sources fit together. The explanation does that, and the links let the reader check it. Alternatives considered:
- **Links only, or a table of links,** was rejected because the reader still has to work out how the sources fit together.
- **A full section in every document** was rejected because it would add length to small changes without helping the reader. Repeating the scope's section in its PR would also create two versions that could come to disagree.
- **Putting the whole rule in `process.md`** was rejected under decision 0013. The principle applies to everything an agent writes to the researcher, so it goes there. The details are needed only for proposals and explanations.

**Consequences:**
- The principle is in [`process.md` §4](../process.md#4-talking-with-the-researcher), and the detailed rule is in the [review topic](../process/review.md#presentations). The scope and PR templates have the section. `hild-scope` and `hild-explain` fill it in from the records.
- `hild-digest` looks for documents that rely on a decision without linking to it, and for wiki pages that merged PRs proposed but nobody wrote.
- Scope issues and PRs may be longer. Existing ones are not rewritten.

**Validation:** the evidence for this rule comes from one project, and whether the section is worth its length over time is not known. PR #PRNUM reports what was checked and what was not. One agent run cannot show that the behavior is reliable. If researchers still cannot follow a document, or find the sections too long, the rule should be reviewed.
