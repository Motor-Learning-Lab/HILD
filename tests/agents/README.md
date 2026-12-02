# Agent behavior tests

Work in progress for [scope #53](https://github.com/Motor-Learning-Lab/HILD/issues/53).
Live execution is **not implemented**. The command below validates arguments and
reports a plan without starting an agent:

```sh
python tests/agents/run.py --agent claude --scenario new-chat --time-limit-seconds 120 --session-limit 1 --cost-limit-usd 1.50 --dry-run
```

Choose an agent (`claude`, `codex`, `copilot`) and scenario (`new-chat`,
`new-work`, `installation`) and provide explicit time and session limits.
Claude also requires a per-attempt cost limit of at most $1.50. The dry run
does not prove that a real execution would respect these limits. The total
Claude budget, real session counting, isolation, trust, logging, result
persistence, and agent adapters still need implementation. Without `--dry-run`,
the command refuses to run and returns a nonzero status. No live agent tests
have been run for this work.

The disclosure helper flags some common secrets and local paths; it cannot
prove that output is safe to publish. A human must inspect evidence before it
is posted.
