# Agent behavior tests

Work in progress for [scope #53](https://github.com/Motor-Learning-Lab/HILD/issues/53).
The draft is not ready for use as evidence; see the PR for live test results
and their limitations.

A dry run validates arguments and starts no agent:

```sh
python tests/agents/run.py --agent claude --scenario new-chat --time-limit-seconds 120 --session-limit 1 --cost-limit-usd 1.50 --dry-run
```

Choose an agent (`claude`, `codex`, `copilot`) and scenario (`new-chat`,
`new-work`, `installation`) and provide explicit time and session limits.
Claude requires a per-attempt cost limit of at most $1.50. A dry run does not
prove that a real execution would respect these limits.

To prepare a fixture without starting an agent, replace `--dry-run` with
`--prepare-only --output-dir /tmp`. This creates a local HILD checkout and a
test project without remotes, with an inert `gh` and a separate setup home.
The fixture and a private result are retained outside the checkout. Setup
isolation alone does not establish that an agent session is isolated.

A draft Codex adapter supports `new-chat` and `new-work` only. It requires
`--run-codex --confirm-billing --output-dir /tmp --ledger /tmp/hild-53-ledger.json`.
**Before the first run, the researcher must hear the current billing
information and agree**, as the scope requires. Reuse the same ledger for every
attempt, including debugging: using another ledger defeats the cumulative
session limit. The adapter disables shell network access, uses a restricted
filesystem profile, and does not bypass project hook trust. It excludes user
configuration, though managed settings and global skills may still apply.
Two Codex scenarios have been exercised in local fixtures; project-local
configuration was untrusted, so hook behavior remains unknown. Codex
installation, Claude and Copilot live adapters remain unimplemented.

Results contain unredacted logs and are private. The disclosure helper flags
some common secrets and local paths; an empty warning list cannot prove that
output is safe to publish. A person must inspect it before posting evidence.
Preserve the evidence required by [scope #53](https://github.com/Motor-Learning-Lab/HILD/issues/53)
before deleting test repositories. A result stays unknown until its facts and
replies have been reviewed by a person.
