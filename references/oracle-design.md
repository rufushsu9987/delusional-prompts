# Oracle Design & Trap Prevention

Practical reference for locking ungameable 3-part verification oracles (`Metric / Pass-Fail Check`, `Preserved Contract`, `Anti-Gaming Rules`) across diverse engineering breakthroughs without falling into real-world traps.

## Table of Contents

- [1. Performance & Latency Oracles](#1-performance--latency-oracles)
- [2. Structural Simplification & Deletion Oracles](#2-structural-simplification--deletion-oracles)
- [3. Regression-Elimination & Property/Mutation Oracles](#3-regression-elimination--propertymutation-oracles)
- [4. Correctness, State & Boundary Oracles](#4-correctness-state--boundary-oracles)
- [5. Reliability, Chaos & Flake-Free Loop Oracles](#5-reliability-chaos--flake-free-loop-oracles)
- [6. Custom Target 3-Part Oracle Gate](#6-custom-target-3-part-oracle-gate)
- [7. Safe Isolation & Two-Tier Verification](#7-safe-isolation--two-tier-verification)

---

## 1. Performance & Latency Oracles

### Anti-Theater Rules

1. **Entrypoint Anchor**: Measure the baseline at the **user-named entrypoint** (CLI invocation, HTTP route, worker job, build command) using production-representative `N`, payload shape, and concurrency. Never invent a warm, mocked, in-memory micro-benchmark and report it as an end-to-end gain. Micro-benchmarks are allowed **only** as drill-downs on a phase already measured at `>= 30%` of E2E wall time.
2. **Five-Phase Attribution**: Before changing code, attribute baseline wall time across:
   - `cold_start`: process/runtime boot, module import graph, schema/regex compilation
   - `io_db_net`: database queries, pool wait, network/disk roundtrips
   - `serialize_parse`: JSON/CSV/Protobuf encoding, decoding, and schema validation
   - `cpu_compute`: algorithmic loops, sorting, hashing, data-structure traversal
   - `alloc_gc`: heap allocation churn, GC pauses, peak RSS
3. **Profiler `EPERM` / Missing-Tool Fallback**: Sampling profilers (`perf`, `py-spy`, `0x`, `samply`) frequently hit permission errors (`EPERM`) or missing binaries in containers and macOS. When they fail, immediately instrument coarse monotonic timing spans (`performance.now()`, `time.perf_counter_ns()`, `time.Now()`, `Instant::now()`) around phase boundaries—never guess hotspots from reading code.
4. **Cold vs. Warm Parity**: Report **cold-start** (fresh process, unprimed caches) separately from **steady-state** (`p50`, `p95`, `p99`, throughput, peak RSS / bytes allocated) at target concurrency.
5. **Explicit Equivalence Contract**: Snapshot outputs, field ordering, null-vs-omitted keys, rounding precision, error types/codes, and side effects (writes, audit logs, emitted events) across normal, empty/null, boundary, and malformed inputs. Any allowed normalization rule must be declared *before* optimization.

### Stack Profiling & Benchmark Reference

| Stack | CPU / Wall Profiler | Memory / Alloc Profiler | Timing-Span Fallback & Benchmark |
|---|---|---|---|
| TS/JS | `node --cpu-prof`, `0x` | `node --heap-prof` | `performance.now()` spans; `mitata`, `tinybench`, `vitest bench` |
| Python | `py-spy record`, `cProfile` | `tracemalloc`, `memray` | `time.perf_counter_ns()` spans; `pytest-benchmark`, `timeit` |
| Go | `go test -cpuprofile`, `pprof` | `go test -benchmem` | `time.Now()` spans; `go test -bench=. -count=10` + `benchstat` |
| Rust | `samply`, `perf`, `cargo flamegraph` | `dhat`, `heaptrack` | `std::time::Instant` spans; `criterion`, `divan` |

### High-Leverage Architectural Bets

Attack dominant phases in order of leverage: algorithmic complexity ($O(N^2) \to O(N \log N)/O(N)$), N+1 query/RPC collapse (`JOIN`, `ANY($1)`, pipelining), hoisting regex/schema compilation out of loops, streaming zero-copy codecs, buffer reuse, lock sharding/bounded worker pools, and SQL/storage pushdown.

---

## 2. Structural Simplification & Deletion Oracles

### Chesterton's Fence Reachability Gate

Static dead-code analyzers (`knip`, `vulture`, `deadcode`, `cargo clippy`) output **candidates only**, never unconditional deletion lists. Before deleting any file, export, route, flag, or script, grep across **all** repository files including:

- `.github/`, `Dockerfile*`, Kubernetes/Helm/Terraform manifests, and cron configs
- `package.json` scripts, `pyproject.toml` entrypoints, `Makefile` targets
- Dynamic loaders (`import()`, `importlib`, `getattr`, reflection/serialization tags), webhook handlers, and runtime feature flags

Mark any externally triggered or dynamically loaded symbol whose liveness cannot be proven dead as **`Uncertain — keep & flag`**, never delete it.

### Boundary-Preservation Check

Before inlining a wrapper chain (`Controller -> Facade -> Service -> Repository`), removing a single-implementation interface, or merging similar handlers, verify they share identical:

- Authentication, authorization, and tenant-scoping guards
- Database transaction scopes and commit/rollback boundaries
- Retry, timeout, and error-mapping semantics
- Required testing or dependency-injection seams

### Code-Only LOC Accounting & Essential-Floor Exit

- Measure non-test, non-generated **code lines only** (excluding tests, comments, blank lines, docs, migrations/seed `.sql`, and lockfiles—e.g. `tokei` `Code` column with tests/generated/migrations excluded).
- **Banned shortcuts**: deleting tests/assertions, disabling strictness (`any`, `@ts-ignore`, `# type: ignore`), stripping invariant comments, or compressing statements onto single lines.
- **Essential-floor exit**: Once verified dead paths, genuine pass-through wrappers, duplicate helpers, and hand-rolled utilities replaceable by stdlib/existing dependencies are removed cleanly, stop and report the verified cut % instead of dismantling domain boundaries to hit an arbitrary target.

---

## 3. Regression-Elimination & Property/Mutation Oracles

### Noise-Resistant Git Mining & Shallow/Messy Fallback

1. Filter commit noise:
   ```bash
   git log --no-merges --grep='\bfix\b\|\bbug\b\|regression\|crash\|panic\|race\|overflow\|off-by-one' -i --stat -n 50
   ```
   Ignore lockfile/docs/typo/lint-only commits, inspect `--stat` before reading full diffs, and prioritize the **top 5–8 highest-severity failure classes** on a default `L1` pass.
2. **Shallow or messy history fallback**: When `git rev-list --count HEAD <= 5` (shallow clone) or `> 50%` of commit messages lack signal (`wip`, `oops`, bare squash merges), mine existing regression test diffs, `CHANGELOG`/issues, and Tier-1 boundary modules paired with targeted fault synthesis.

### Generalization & Mandatory Detection-Power Gate

Turn point fixes into universal laws using native libraries (`fast-check`, `hypothesis`, `rapid`, `proptest`): Roundtrip (`decode(encode(x)) == x`), Idempotency (`f(f(x)) == f(x)`), Partition Conservation, Ledger Conservation, Reference Oracle Equivalence, or State-Machine Model Equivalence.

- **Zero-Escape-Hatch Detection Gate**: Never accept a new property test until you witness it **FAIL with a shrunk counterexample** against either a temporary revert of the fix OR a single-line bug-reproducing mutant in a scratch copy. Properties that still pass on the mutant (tautologies, mirrored implementation logic, over-constrained `assume()`) must be rewritten or deleted.
- **CI Budget & Determinism**: Keep default added runtime `<= 2s` per property (`<= 10s` total default CI addition; gate heavy fuzzers behind explicit fuzz/nightly tags). Ban unseeded RNG, wall-clock `now()`, and external side effects; commit shrunk regression files (`@example`, `proptest-regressions/`, `testdata/fuzz/`).

---

## 4. Correctness, State & Boundary Oracles

### Tier-1 Risk Ranking

Inventory implicit invariants by risk within the locked scope first:

1. **Tier 1 (Audit First)**: Money/ledger conservation & rounding, auth/tenant isolation, terminal state exclusivity & uniqueness, concurrency/TOCTOU races.
2. **Tier 2**: Bounds, nullability, UTF-8/encoding edge cases, config/payload parsing.

### Native-First Proof-Cost Ladder

Exhaust cheaper, code-bound checks before heavier tools:

1. **Compile-time & DB constraints**: Discriminated unions + exhaustive `assertNever`/`match`, branded IDs, Parse-Don't-Validate edge decoders, typestate transitions, SQL `CHECK`/`UNIQUE`/`SERIALIZABLE`, plus negative compile tests (`@ts-expect-error`, `compile_fail`, strict `tsc`/`pyright`/`mypy`/`clippy` with `0` new suppressions).
2. **Stateful interleaving & fault replay**: 30–60 line `fc.asyncModelRun`, `RuleBasedStateMachine`, `rapid.StateMachine`, `go test -race`, or `loom` directly exercising real code paths.
3. **External provers (`Z3`, `TLA+`, `Lean`, `Alloy`, `Kani`)**: Invoke **ONLY** when **(a)** already installed (`command -v`) OR explicitly requested/approved by the user, AND **(b)** native checks cannot cover the protocol or arithmetic combinatorics. Hard rule: **zero unprompted prover installs**, `<= 2 min` setup check before falling back.

### Honest Verdict Protocol

- **`Proven (in code)`**: Verified directly on executable code/schema (strict typecheck, DB constraint, Kani) with explicit bounds and assumptions.
- **`Proven (abstract model only; code binding via <check>)`**: Proven in a standalone model (`.tla`, Z3 `.py`, Alloy) paired with the concrete test, transaction guard, or runtime assertion binding code to that assumption.
- **`Counterexample found`**: Minimal failing input/trace, root cause, fix, and regression test.
- **`Guarded assumption`**: Unprovable external boundary (e.g., third-party webhook ordering) guarded by runtime validation and monitoring assertions.

---

## 5. Reliability, Chaos & Flake-Free Loop Oracles

### Fault-Injection & Crash-Recovery Oracles

- Build a deterministic local replay harness over injectable I/O, clock, RNG, and storage boundaries.
- Inject duplicate and out-of-order deliveries, `429`/`500`/timeout failures, mid-write process crashes, and expired worker leases across seeded runs.
- Assert **zero double-writes**, **zero torn files/partial commits** (atomic `temp + fsync + rename`, CAS/version checks, unique idempotency keys, transactional outbox), and **zero stuck `IN_PROGRESS` states** upon recovery.

### Build, Test & CI Loop Oracles

- Measure baseline cold + warm `build + typecheck + test` times and locate dominant wait causes (per-file container/DB teardown, `sleep()` polling, barrel imports, forced serial execution).
- Lock a flake-free exit oracle: **N consecutive parallel, shuffled-order runs** (default `N = 10`) with **`0` failures**, test count `>=` baseline, **`0` new skips**, **`0` retry masking**, and **`0` loosened assertions**.

---

## 6. Custom Target 3-Part Oracle Gate

Accept **any** novel quantifiable engineering target outside classic patterns (e.g., Docker image footprint, CLI binary cold boot, bundle size, zero-downtime migration safety) **only** after locking all three parts before editing:

| Oracle Part | Requirement | Example (Docker Image Size Cut) |
|---|---|---|
| **(a) Objective Check** | Exact command measuring the real target artifact | `docker image inspect` byte size + cold `/healthz` latency |
| **(b) Preserved Contract** | Functional E2E checks & runtime dependencies intact | Full HTTP/TLS/tzdata/native-addon integration smoke test inside built container |
| **(c) Anti-Gaming Rule** | Banned shortcuts that fake the metric | No stripping required CA certs/`tzdata`, no lazy startup downloads |

**Subjective Goal Translation**: Do not edit code for purely subjective prompts (*"make the code 10x cleaner"*, *"make DX 10x better"*, *"cut cloud bill 10x"* without local billing/telemetry) until anchored to a measurable automated oracle. Ask what would be observably different if the goal were achieved, then propose 2–3 measurable targets.

---

## 7. Safe Isolation & Two-Tier Verification

1. **Git Status & Dirty-WIP Preservation**: Run `git status --short` first. Default to a local branch (`git switch -c delusional/<target>`). If dirty WIP exists, preserve it explicitly (named WIP stash/commit or clean separation) before editing. Only create a sibling `git worktree` when the tree is clean, parent paths are writable, and dependencies (`node_modules`, `.venv`, `target/`) won't trigger slow rebuilds.
2. **Pre-Existing Baseline Delta**: Capture pre-existing failing tests, lint warnings, and type errors up front. Judge every step strictly by **delta** (`0` new regressions); never drift into fixing unrelated legacy lints.
3. **Two-Tier Verification Loop**:
   - **Per-step (fast)**: Run targeted unit, typecheck, and contract oracle checks after every single bet/cut.
   - **Baseline & Exit (full)**: Run the complete build, lint, typecheck, test, and oracle suite at baseline and before final delivery.
4. **Single-Bet Revert, Climb & Stop-Loss**: Test one hypothesis per step; revert failed bets before starting the next, unless the card declared a valley with a checkpoint and step limit *in advance*. After 2 low-yield bets, name the assumption they shared and re-fork once ([reframing.md](reframing.md)). Trip **Stop-Loss** after 2 broken harness runs, 2 more low-yield bets after that climb, or when the shared assumption is a `LAW` or `CONTRACT`; then report the honest ceiling.
