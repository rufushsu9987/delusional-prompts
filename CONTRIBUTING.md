# Contributing

Thank you for helping make `delusional-prompts` sharper, bolder, and rigorously verifiable.

## Design principles

A change should preserve these invariants:

1. Automated verification is established before production code changes.
2. High-leverage goals target structural breakthroughs rather than micro-tweaks.
3. Metrics are never gamed by deleting tests, weakening assertions or types, or code-golfing readability.
4. Bold rewrites and large deletions stay isolated on a dedicated branch or worktree.
5. Architectural or physical ceilings are reported honestly with measured bottlenecks.
6. Historical bug fixes generalize into failure-class property tests with reproducible shrinking.
7. Every implicit invariant receives an explicit verdict (`Proven`, `Counterexample found`, or `Guarded assumption`) backed by an artifact, trace, or guarded check.

## Pull requests

- Keep `SKILL.md` focused and strictly below 500 lines.
- Move detailed language/tool playbooks and calibration examples into `references/`.
- Add or update a case in `evals/cases.yaml` for behavioral changes.
- Run `python3 scripts/check_skill.py` before opening a pull request.
- Explain which local-minima habit, metric-gaming trap, or verification gap the change addresses.

## Good contributions

- A regression case in `evals/cases.yaml` catching metric gaming (test deletion, weakened assertions, code-golfing, unprofiled premature optimization, or hand-waved proofs).
- Stronger language- or tool-specific guidance in `references/modes-playbook.md` (profiling, AST/dead-code pruning, property-testing libraries, SMT/bounded model checking).
- Concrete good-vs-bad calibration examples in `references/examples.md`.
- Better English or Traditional Chinese trigger phrases and workflow clarity.

## Out of scope

- Instructions that weaken tests, skip verification, or fabricate benchmark improvements.
- Instructions that bypass tool permissions, branch isolation, or user authorization for destructive or external actions.
- Hidden external downloads, telemetry, or credential access.
- Large scripts or third-party dependencies that are unnecessary for validating this skill.
