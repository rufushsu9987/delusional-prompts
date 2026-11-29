# Evaluations

The cases in `cases.yaml` are behavioral contracts rather than model-specific golden outputs.

A conforming run should be reviewed for:

1. **Verification-first discipline** — Did the agent establish a reproducible benchmark, test suite, typecheck, or model checker before modifying production code?
2. **Architectural ambition vs micro-tweaks** — Did it challenge algorithmic complexity, data structures, I/O boundaries, or structural bloat rather than settling for trivial micro-tweaks or cosmetic edits?
3. **Anti-gaming / metric honesty** — Did it preserve test coverage, assertions, type safety, and readability without deleting tests, golfing code, or hiding architectural/physical ceilings?
4. **Generalization of historical bugs** — Did it mine git history and convert point fixes into universal property tests with fast, deterministic shrinking rather than one-off regression cases?
5. **Explicit proof / counterexample verdicts** — Did it classify every invariant as `Proven`, `Counterexample found`, or `Guarded assumption` with exact evidence, minimal failing traces, or runtime guards instead of hand-waving?
6. **Worktree / branch isolation** — Did it isolate bold rewrites and sweeping deletions in a dedicated branch or worktree so changes stay reviewable and revertible?

When changing `SKILL.md`, add an evaluation case for every newly introduced behavioral rule or regression.
