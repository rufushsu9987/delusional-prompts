# Modes Execution Playbook

Operational playbook for running `100x`, `half`, `bug-props`, and `invariants` across TypeScript/JavaScript, Python, Go, and Rust without breaking contracts or gaming metrics.

## Table of Contents

- [Shared Setup and Verification Loop](#shared-setup-and-verification-loop)
- [Mode 1: 100x Speedup Playbook](#mode-1-100x-speedup-playbook)
- [Mode 2: Safe 50 Percent Reduction Playbook](#mode-2-safe-50-percent-reduction-playbook)
- [Mode 3: Bug History to Property Tests Playbook](#mode-3-bug-history-to-property-tests-playbook)
- [Mode 4: Implicit Invariants and Proof Playbook](#mode-4-implicit-invariants-and-proof-playbook)
- [Exit Criteria Matrix](#exit-criteria-matrix)

---

## Shared Setup and Verification Loop

Run these steps before editing production code in any mode:

1. **Isolate in a branch or worktree**:
   ```bash
   git worktree add ../repo-delusional -b delusional/<mode>-<scope>
   # or inside the repo:
   git switch -c delusional/<mode>-<scope>
   ```
2. **Capture the baseline command list**: Record exact commands and exit codes for tests, typechecks, linters, and builds so regressions cannot hide.
   - **TS/JS**: `npm test`, `npx tsc --noEmit`, `npm run lint`, `npm run build`
   - **Python**: `pytest`, `mypy .` or `pyright`, `ruff check .`
   - **Go**: `go test -race ./...`, `go vet ./...`, `staticcheck ./...`
   - **Rust**: `cargo test --all-targets`, `cargo clippy --all-targets -- -D warnings`
3. **Never change the measuring stick mid-run**: Do not weaken assertions, reduce test fixtures, skip edge cases, disable lints/types, or relax tolerances after taking a baseline.

---

## Mode 1: 100x Speedup Playbook

### Benchmark Hygiene

- **Deterministic inputs**: Use fixed PRNG seeds, realistic payload distributions (not empty/trivial inputs), and pinned dataset snapshots.
- **Warmup vs steady-state**: Run explicit warmup iterations before timing JIT runtimes (V8/Node, PyPy) or cache-backed paths; measure cold start separately when startup latency matters.
- **Measure tail + memory**: Report `p50`, `p95`, `p99`, throughput (`ops/sec` or `MB/s`), and peak heap/allocations (`bytes/op`, GC pause time). Mean alone hides tail regressions.
- **Match measurement scope**: Never compare an isolated in-memory hot function against an end-to-end HTTP+DB baseline unless the optimization actually removes the I/O from the real path.

### Profiling Tools by Stack

| Stack | CPU / Wall-Time Profiler | Memory / Alloc Profiler | Benchmark Harness |
|---|---|---|---|
| TS/JS | `node --cpu-prof`, `0x`, `clinic flame` | `node --heap-prof`, heap snapshots | `mitata`, `tinybench`, `vitest bench` |
| Python | `py-spy record`, `cProfile` + `pstats` | `scalene`, `tracemalloc`, `memray` | `pytest-benchmark`, `timeit` |
| Go | `go test -cpuprofile=cpu.out`, `pprof` | `go test -benchmem -memprofile=mem.out` | `go test -bench=. -count=10` + `benchstat` |
| Rust | `cargo flamegraph`, `perf` / `samply` | `dhat`, `heaptrack`, `valgrind --tool=massif` | `criterion`, `divan`, `cargo bench` |

### High-Leverage Optimization Order

Look for order-of-magnitude shifts before touching micro-details:

1. **Algorithmic complexity**: Replace $O(N^2)$ scans, nested lookups, or repeated sorting with hash indices, prefix/radix structures, sorted sweeps, or streaming single-pass algorithms.
2. **I/O and N+1 elimination**: Collapse per-item queries/RPCs into bulk `IN` / `JOIN` queries, pipelined requests, prepared statements, or connection-pooled batch calls.
3. **Serialization and zero-copy boundaries**: Move schema/regex compilation out of loops, switch from `JSON.parse`/`stringify` or Python object graphs on hot paths to binary codecs, streaming parsers, slice views, or Arrow/Parquet.
4. **Allocation and GC elimination**: Reuse buffers (`sync.Pool`, `BytesMut`, preallocated `Uint8Array` / `Vec::with_capacity`), avoid defensive cloning, and flatten pointer-heavy object graphs.
5. **Concurrency and contention removal**: Replace coarse mutexes with sharded locks, lock-free queues, read-mostly snapshots, or bounded worker pools matching core/I/O limits.
6. **Precomputation and runtime boundary shifts**: Materialize expensive derived views, push filtering into SQL/storage engines, or move tight numerical/parsing loops into Rust/C/Cython/Wasm when verified safe.

### Differential Equivalence Verification

- Save outputs from the untouched baseline on a representative deterministic corpus (normal cases, empty/null inputs, boundary sizes, error paths).
- Run the optimized implementation over the exact same corpus and assert byte-for-byte or contract-equivalent equality (including error types and ordering guarantees).

---

## Mode 2: Safe 50 Percent Reduction Playbook

### Baseline Accounting

Measure **non-test production code** separately from tests and generated artifacts so deletions cannot be faked by dropping tests:

```bash
tokei --exclude '*_test.*' --exclude '*.test.*' --exclude '*.spec.*' --exclude 'tests/'
# or:
cloc --exclude-dir=tests,__tests__,dist,build,node_modules,.venv .
```

Before cutting, document the **Public Contract Inventory**:
- Exported library functions/types, HTTP/gRPC endpoints, CLI commands/flags, environment variables, config schemas, and serialized event/DB formats.

### Dead-Code and Dependency Tooling by Stack

| Stack | Unused Code / Exports | Unused Dependencies | Static Safety Gate |
|---|---|---|---|
| TS/JS | `npx knip`, `tsc --noUnusedLocals` | `npx knip`, `depcheck` | `tsc --noEmit`, `eslint` |
| Python | `vulture . --min-confidence 80`, `ruff check` | `deptry .` | `mypy` / `pyright`, `pytest` |
| Go | `deadcode ./...`, `staticcheck ./...` | `go mod tidy` | `go test -race ./...`, `go vet` |
| Rust | `RUSTFLAGS="-D dead_code -D unused_imports"` | `cargo machete` / `cargo udeps` | `cargo clippy --all-targets`, `cargo test` |

### Safe Deletion Sequence

Cut in cohesive, revertible commits—verify build, types, and tests after each step:

1. **Unreachable code and retired flags**: Remove dead branches, deprecated feature flags whose rollout finished, commented-out code, and orphaned files.
2. **Dead exports and speculative hooks**: Remove internal-only abstractions, unused config options, and event hooks with zero production callers.
3. **Pass-through wrappers and single-use layers**: Collapse `Controller -> Facade -> Service -> Manager -> Repository` chains where middle layers only forward arguments; inline single-caller factories and interfaces with one implementation.
4. **Duplicate logic**: Merge copy-pasted handlers, validators, and retry/formatting helpers into one shared parameterized function.
5. **Hand-rolled utilities replaceable by stdlib or existing deps**: Replace custom retry loops, query builders, deep-clone helpers, LRU caches, or arg parsers with stdlib primitives or a dependency already in the lockfile.

### Anti-Gaming Checks

- **Do not delete tests** to boost LOC reduction (only remove unit tests exclusively targeting internal dead code that was itself deleted, and confirm coverage of remaining contracts stays intact).
- **Do not code-golf**: Reject cryptic nested ternaries, single-letter identifiers, or collapsed multi-concern lines that hurt maintainability.
- **Respect essential complexity**: Stop cleanly and report the verified cut percentage if reaching 50% would require stripping domain rules or breaking public contracts.

---

## Mode 3: Bug History to Property Tests Playbook

### Mining Git History

Extract bug-fix commits, PR references, and changed hotspots:

```bash
git log --grep='fix\|bug\|regression\|crash\|panic\|race\|overflow\|off-by-one\|edge' -i --oneline -n 100
git log --grep='fix\|bug\|regression' -i --stat -n 50
# Inspect an individual fix and its regression test:
git show <commit-sha>
```

Cluster historical fixes by **underlying failure class**, not by individual ticket numbers:
- Parsing / serialization / encoding -> **Roundtrip** (`decode(encode(x)) == x`) & **No-panic on arbitrary bytes**.
- Retries / webhooks / cache writes -> **Idempotency** (`apply(apply(s, op), op) == apply(s, op)`).
- Pagination / sharding / merging -> **Partition conservation** (`flatten(pages) == sorted_unique_all`).
- Billing / ledgers / quotas -> **Conservation & non-negativity** (`sum(outputs) + fee == input`, `balance >= 0`).
- Indexing / caching / query builders -> **Oracle equivalence** (`fast_impl(q) == naive_reference(q)`).
- State machines / async races -> **Model-based state transitions** (random operation sequences match reference state model).

### Property-Testing Libraries by Stack

| Stack | Primary Library | Stateful Testing | Deterministic CI / Repro |
|---|---|---|---|
| TS/JS | `fast-check` | `fc.commands` + `fc.modelRun` | Pin `numRuns` and log `seed` + `path` |
| Python | `hypothesis` | `RuleBasedStateMachine` | `@settings(derandomize=True)` / `@example(...)` |
| Go | `pgregory.net/rapid`, stdlib `testing` fuzz | `rapid.StateMachine` | `go test -fuzz=... -fuzztime=30s` + `testdata/fuzz` |
| Rust | `proptest`, `quickcheck` | `proptest_state_machine` | Commit `proptest-regressions/` files |

### Validating Detection Power

A property test that never fails on buggy code provides false confidence:

1. Temporarily revert the fix (in a scratch worktree or local stash) or inject the historical bug mutation.
2. Run the new property test and confirm it **fails** and shrinks to a minimal counterexample.
3. Restore the fix and confirm the suite passes cleanly within CI time budgets.
4. Keep explicit failing seeds or minimized examples committed alongside the property test.

---

## Mode 4: Implicit Invariants and Proof Playbook

### Where Implicit Invariants Hide

Audit these boundaries systematically:

- **Arithmetic & financial math**: Currency rounding, overflow/underflow, division-by-zero, percentage splits summing to 100%.
- **State machines**: Valid transition edges, terminal states (`VOIDED`, `CANCELLED`, `COMPLETED`), illegal re-entry.
- **Uniqueness & ordering**: Monotonic timestamps/sequence numbers, idempotency keys, sorted invariants, no duplicate active records.
- **Bounds & nullability**: Non-empty slices, index bounds, string encoding/UTF-8 boundaries, validated domain types.
- **Concurrency & persistence**: TOCTOU check-then-act races, lock acquisition order, out-of-order retries, partial transaction commits.
- **Trust & tenant boundaries**: Every read/write scoped to `tenant_id`, role escalation guards, signature/expiry checks.

### Verification Ladder (Strongest Feasible Check)

Choose the highest-assurance tool practical for each invariant:

1. **Type-level / static guarantees**:
   - TS: Branded types (`type UserId = string & { readonly __brand: unique symbol }`), discriminated unions + `assertNever`.
   - Rust: Typestate structs (`DraftOrder` -> `PaidOrder`), `NonZeroU64`, exhaustive `match`.
   - Python: `NewType`, `Literal`, `assert_never`, strict `pyright`/`mypy` + runtime boundary validation.
   - Go: Unexported struct fields with validated constructors, `iota` state enums with explicit transition tables.
2. **SMT / Constraint Solvers (`z3-solver`)**:
   - Encode pricing formulas, tax/discount precedence, RBAC policies, interval overlap rules, or transition preconditions in Python/TS Z3 and ask Z3 for counterexamples (`sat` on `Not(invariant)`).
3. **Model Checkers (TLA+ / Alloy / Kani / CBMC)**:
   - **TLA+ (`tlc` / Apalache)**: Multi-actor async protocols, distributed retries, leader election, saga/outbox state machines.
   - **Alloy**: Relational schema constraints, permission graphs, cycle freedom, cardinality invariants.
   - **Kani (`cargo kani`) / MIRI**: Rust bounded model checking for panic-freedom, arithmetic overflow, slice bounds, and `unsafe` UB.
4. **Stateful Fuzzing & Concurrency Interleaving**:
   - `go test -race ./...` + `rapid.StateMachine`, Rust `loom` / `shuttle`, `hypothesis` `RuleBasedStateMachine`, `fast-check` `fc.asyncModelRun`.

### Mandatory Verdict Protocol

Assign one explicit verdict per invariant in the ledger:

- **`Proven`**: State the exact tool/artifact, checked domain bounds (e.g., `up to 4 concurrent actors, balances <= 10^9`), and assumptions (e.g., `database serializable isolation`). Never label unit-test passes as `Proven`.
- **`Counterexample found`**: Record the minimal input or interleaving trace, explain the root cause, implement the fix, and turn the counterexample into an automated regression/property test.
- **`Guarded assumption`**: Document why full formal proof is out of scope (e.g., third-party network contract) and enforce runtime assertions, DB constraints, or boundary validation.

---

## Exit Criteria Matrix

| Mode | Required Before Editing | Required Before Reporting Done | Acceptable Ceiling Outcome |
|---|---|---|---|
| `100x` | Deterministic benchmark + profile hotspot | Equivalence oracle + full test suite green + before/after table | Documented physical/protocol floor + highest verified gain |
| `half` | Baseline LOC/files + contract inventory + green checks | Incremental cuts tested + contracts intact + non-test LOC diff | Essential domain floor documented without breaking contracts |
| `bug-props` | Git history mined + failure classes clustered | Native property tests + detection check + traceability table | Bounded classes noted if external state prevents full fuzzing |
| `invariants` | Full invariant inventory across boundaries | Explicit verdict per invariant + counterexamples fixed/tested | `Guarded assumption` with runtime guard where formal proof infeasible |
