# 0014 — Recording needs no approval; changing the plan is a decision

**Date:** 2026-11-30 · **Status:** Accepted (the researcher merged [PR #52](https://github.com/Motor-Learning-Lab/HILD/pull/52) on 2026-11-30; status corrected in [PR #PRNUM](https://github.com/Motor-Learning-Lab/HILD/pull/PRNUM))

**Relationship to earlier decisions:** None of them changes. [Decision 0002](0002-squash-only-merges.md) says how branches are merged, and [decision 0013](0013-narrow-spine-by-unprompted-need.md) decides what goes in `process.md` and recorded the gap that this decision fills. Decision records still reach `main` only through a reviewed PR.

**Context:** [Scope #42](https://github.com/Motor-Learning-Lab/HILD/issues/42). `process.md` allowed state updates directly on `main` only when the researcher explicitly authorized it. The plan-and-journal topic did not say where to commit a plan update made during open work. Agents therefore either asked each time or relied on permission from an earlier chat, which works against keeping the project's state in files. In practice, plan and journal updates were already being committed directly to `main`.

**Decision:**

1. **Journal entries, and plan updates that only record work done,** are committed and pushed to `main` at each milestone, including while a PR is open. They need no approval, and are reported to the researcher.
2. **Changes to the prospective plan are decisions.** These are changes to goals, the order or content of next steps, or what is deferred. They are handled **in proportion to their size, by judgment rather than a fixed procedure:**
   - a small change needs no scope or PR of its own, and is reported;
   - a change that arises during work on a PR can be part of that PR without amending the scope, perhaps with a comment on the scope issue;
   - new intended work needs a scope.
3. **A mixed update** follows whichever of these rules its prospective part falls under.
4. **A plan change does not by itself require a decision record.** Decision records are for history worth remembering, and whether to write one is also a judgment.

**Why:** the researcher said that journalling is "an essential part of the work", and that recording finished work is "just keeping memory in files and not in chats and that's a basic function of HILD". Plan changes that affect future work are "a sort of decision".
- **Asking before every record** was rejected because it delays the records that let another session continue the work.
- **Sending every prospective change through a scope or PR** was in the first proposal. The researcher rejected it because it left too little room for small changes: "decisions reflect a true history of things we want to remember, so there is a judgement call to be made."

**Consequences:**
- The principle is in `process.md` §5, and §2 points to it. The details are in the [plan-and-journal topic](../process/plan-and-journal.md). `hild-journal` links to those details.
- The agent must judge how large a plan change is. The researcher sees its judgment in the report and can correct it.
- Journal entries made during a PR go to `main`, not to the PR's branch.
- A repository whose rules block direct pushes to `main` cannot follow this as written. It needs an agreed equivalent ([process, §1](../process.md#1-what-hild-is-for)). Whether HILD's own merge settings could cause this is being examined for [#49](https://github.com/Motor-Learning-Lab/HILD/issues/49) and [#16](https://github.com/Motor-Learning-Lab/HILD/issues/16).

**Validation:** the researcher judges from the merged text whether an agent that reads only `process.md` could tell the two kinds of update apart. Tests and a fresh installation check the files and links, not how an agent behaves.
