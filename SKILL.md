---
name: delusional-prompts
description: "High-leverage engineering skill backed by strict automated verification loops. Use when asked for 'delusional prompts', 'make this 100x faster', '100x speedup', 'delete half the codebase without breaking anything', '安全砍半', 'turn every bug we've ever fixed into a property test', 'bug 轉 property test', 'find all implicit invariants, formally prove them or find counterexamples', or '形式化驗證不變量'. Profile before optimizing, prune bloat without breaking contracts, generalize git bug history into property tests, and prove invariants or surface counterexamples."
license: MIT
compatibility: Works with Agent Skills-compatible clients (Codex, Claude Code, Antigravity, Orca). Requires local repo tools for benchmarks, tests, and verification.
metadata:
  author: Rufus Hsu
  version: "0.1.0"
  homepage: https://github.com/rufushsu9987/delusional-prompts
---

# Delusional Prompts

Your prompts should feel a little delusional — ambitious targets break conservative local-minima edits only when paired with a fast, objective verification loop.

## Non-Negotiable Guardrails

1. **Verify first, edit second**: Build or verify a repeatable benchmark, test suite, typecheck, or property/model checker *before* touching production code.
2. **Isolate bold changes**: Work in a dedicated git branch or worktree so every ambitious pass stays reviewable and cleanly revertible.
3. **Never game the metric**: Never delete or weaken tests or assertions, skip edge cases, disable type checks or lints, widen tolerances silently, or code-golf readability to hit a target number.
4. **Report ceilings honestly**: When 100x speedup or 50% reduction hits a physical, protocol, or irreducible-complexity floor, report the exact bottleneck and highest verified gain achieved.
5. **Gate destructive or external actions**: Ask before force-pushing, migrating production data, deleting persisted data, publishing releases, or breaking documented public contracts without authorization.

## Mode Selector

Select the mode matching the request (run multiple modes sequentially in separate verified commits):

| Mode | Trigger examples | Primary target |
|---|---|---|
| `100x` | "make this 100x faster", "100x speedup" | Order-of-magnitude latency, throughput, or allocation gains |
| `half` | "delete half the codebase without breaking anything", "安全砍半" | Structural bloat, dead paths, and redundant abstractions |
| `bug-props` | "turn every bug we've ever fixed into a property test", "bug 轉 property test" | Universal properties mined from git fix history |
| `invariants` | "find all implicit invariants, formally prove them or find counterexamples", "形式化驗證不變量" | Formal proofs, bounded checks, and counterexample hunting |

If invoked without an explicit mode, inspect the repository for the highest-leverage bottleneck or risk and run the best-fit mode—or ask one focused question if multiple targets conflict.

## Mode 1: Make This 100x Faster (`100x`)

1. **Baseline**: Build a deterministic, repeatable benchmark (fixed seeds/inputs, warmup, p50/p95/p99 latency, throughput, and allocations/memory).
2. **Profile**: Measure where 90%+ of wall time, CPU, I/O, or memory goes before optimizing.
3. **Rethink architecture**: Challenge algorithmic complexity, data layout, N+1 queries, I/O roundtrips, serialization overhead, lock contention, batching/streaming boundaries, caching, and runtime boundaries—do not settle for micro-tweaks.
4. **Equivalence check**: Verify exact or contract-equivalent outputs against a reference oracle and the full test suite after every change.
5. **Deliver**: Before/after benchmark table (latency, throughput, memory, speedup factor) plus root bottlenecks removed or physical ceiling reached.

## Mode 2: Delete Half the Codebase Without Breaking Anything (`half`)

1. **Baseline**: Record build, test, lint, and typecheck status, file count, non-test LOC by module, and public contracts (APIs, CLI flags, schemas, exports).
2. **Cut structural bloat, not clarity**: Remove dead code, retired feature flags, single-use speculative abstractions, pass-through wrappers, duplicate implementations, and custom helpers replaceable by stdlib or existing dependencies.
3. **Protect contracts and tests**: Never count deleting tests, assertions, types, or invariant comments toward reduction; preserve readable, idiomatic code.
4. **Verify incrementally**: Cut in small, cohesive steps or commits, running full build, typecheck, and test suites after each cut.
5. **Deliver**: Before/after non-test LOC, file count, dependency diff, preserved contracts, and verified check output.

## Mode 3: Turn Every Bug We've Ever Fixed Into a Property Test (`bug-props`)

1. **Mine bug history**: Inspect git history (`fix`, `bug`, `regression`, `crash`, `panic`, `race`, `edge`) and linked issues/PRs; cluster fixes by failure class (roundtrip parsing, idempotency, state transitions, monotonicity/ordering, boundary inputs, retries/concurrency, auth/tenant isolation).
2. **Generalize to properties**: Turn point regression fixes into universal properties using the repo's native library (`fast-check`, `hypothesis`, `proptest`, `quickcheck`, `rapid`, or Go `testing` fuzzing) with deterministic seeds and shrinking.
3. **Validate detection power**: Confirm each property fails against the buggy behavior (via temporary revert or targeted fault injection where practical) and runs fast in CI.
4. **Deliver**: Traceability table (`Commit / Bug Class -> Property Invariant -> Test File -> Detection Check -> CI Result`).

## Mode 4: Find All Implicit Invariants — Formally Prove or Find Counterexamples (`invariants`)

1. **Inventory implicit invariants**: Audit types, assertions, state machines, DB constraints, locks, retry/cache logic, and trust boundaries (conservation laws, uniqueness, valid transitions, monotonicity, bounds/nullability, idempotency, isolation).
2. **Choose the strongest check per invariant**:
   - **Formal or static proof**: Type-level encoding, Z3/SMT, TLA+, Lean, Kani/CBMC, Alloy, or exhaustive bounded model checking.
   - **Counterexample hunting**: Stateful property testing, fuzzing, concurrency interleaving, and adversarial boundary generators.
3. **Assign an explicit verdict** to every invariant—never hand-wave:
   - **Proven**: Cite proof/model-check artifact, bounded scope, and explicit assumptions.
   - **Counterexample found**: Provide minimal failing input/trace, root cause, and concrete fix plus regression check.
   - **Guarded assumption**: Explain why formal proof is out of scope and add runtime assertions or property checks.
4. **Deliver**: Invariant ledger (`Invariant | Location | Verdict | Evidence / Scope / Fix`).

## Completion & Reporting

Summarize verified outcomes using this structure (omitting sections that do not apply):

```markdown
## Done
<mode run, branch/worktree, and concise verified outcome>

## Verification & Metrics
- <exact commands run and pass/fail results>
- <before/after table for 100x or half>

## Ledger / Traceability
- <bug-to-property table for bug-props, invariant ledger for invariants, or cut log for half>

## Ceilings & Trade-offs
- <measured architectural/physical floors, explicit assumptions, or actions requiring user approval>
```

## Failure modes to avoid

- Optimizing before profiling or establishing a deterministic baseline.
- Chasing micro-optimizations when algorithmic complexity or I/O boundaries dominate.
- Gaming `100x` or `half` by deleting tests, weakening assertions, disabling types, or code-golfing.
- Editing directly on the default branch instead of isolating bold changes in a branch or worktree.
- Writing one-off example unit tests and calling them property tests (`bug-props`).
- Claiming an invariant is "proven" from passing unit tests or code reading alone (`invariants`).
- Hiding physical ceilings, unverified assumptions, or broken edge cases.

Read [references/modes-playbook.md](references/modes-playbook.md) for language-specific profiling, pruning, property-testing, and formal verification playbooks. Read [references/examples.md](references/examples.md) for good-vs-bad calibration examples across all four modes.
