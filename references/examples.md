# Universal Engine Instantiations

Every example below applies the **same universal 6-stage engineering engine** (`Anchor -> Expose the Frame -> Fork & Kill Worlds -> 3-Part Hard Oracle -> Bet / Revert / Climb -> Audit & Honest Ceiling`) rather than a fixed menu of modes. These examples focus on the proof half, and their scenarios and numbers are illustrative; for how to *find* the reframe, see [reframing.md](reframing.md). Each contrasts a verified engineering breakthrough against common metric-gaming failures.

## Table of Contents

- [1. Export Pipeline & Cold-Start Speedup (`100x` Performance)](#1-export-pipeline--cold-start-speedup-100x-performance)
- [2. Safe Structural Pruning (`half` + Chesterton's Fence)](#2-safe-structural-pruning-half--chestertons-fence)
- [3. Bug-History Elimination (`bug-props` + Messy Git & Mutant Gate)](#3-bug-history-elimination-bug-props--messy-git--mutant-gate)
- [4. Implicit Invariants & Race Hunting (Native-First vs. Prover Rabbit Hole)](#4-implicit-invariants--race-hunting-native-first-vs-prover-rabbit-hole)
- [5. Flaky, Slow CI & Test Suite (`10x` Flake-Free Loop)](#5-flaky-slow-ci--test-suite-10x-flake-free-loop)
- [6. Crash & Retry Idempotency Under Fault Injection](#6-crash--retry-idempotency-under-fault-injection)
- [7. Making Illegal States Unrepresentable at Domain Boundaries](#7-making-illegal-states-unrepresentable-at-domain-boundaries)
- [8. Off-Menu Target: Container Image & Cold-Boot Footprint (`custom-target`)](#8-off-menu-target-container-image--cold-boot-footprint-custom-target)
- [Stage-4 Gate: Subjective Requests Without an Oracle](#stage-4-gate-subjective-requests-without-an-oracle)

---

## 1. Export Pipeline & Cold-Start Speedup (`100x` Performance)

- **User's Problem**: *"Our nightly invoice export CLI takes `12.4 s` for `10,000` rows. Speed it up."*
- **Scope (`L1`)**: `src/cli/export-invoices.ts` on branch `delusional/export-speed` (dirty WIP preserved on separate stash).
- **Timid Trap**: Replacing `array.map()` with manual `for` loops, or timing a warm in-memory helper on `50` mocked rows.
- **Delusional Reframe**: Cut real CLI end-to-end time by `100x` (`< 150 ms` warm, `< 250 ms` cold) at `N = 10,000` seeded rows.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: Timed CLI entrypoint against seeded Postgres (`N = 10,000`), recording cold-start and steady-state `p50/p95/p99` + peak RSS. Container `perf`/`0x` hit `EPERM`, so monotonic `performance.now()` phase spans measure `cold_start` (`4%`), `io_db_net` (`70%`), `serialize_parse` (`20%`), `cpu_compute` (`4%`), `alloc_gc` (`2%`).
  - *(b) Preserved Contract*: Byte-identical NDJSON lines, exact field ordering, exit codes, validation errors on malformed rows, and audit-log row count.
  - *(c) Anti-Gaming Rules*: No DB mocking, no skipping validation, no warm-only timing.
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: Hypothesis bets collapse `10,000` per-row tax queries into one `JOIN` (`io_db_net` `-99%`), hoist validator compilation out of the row loop, and stream output instead of buffering objects. Warm `p95` drops `12.4 s -> 98 ms` (**`126.5x`**), cold CLI drops `12.9 s -> 185 ms` (**`69.7x`**), peak RSS drops `410 MB -> 28 MB`.
  - *Anti-Gaming Failure*: An earlier draft dropped schema validation and benchmarked a warm 50-row pure function in-memory (`200x` claim) while real CLI cold-start barely moved (`1.3x`).
  - *(Ceiling note)*: If an external HTTP API lacks batching and enforces a `20 req/s` token bucket, the same loop stops honestly at **`14.4x`** via connection reuse + bounded concurrency and reports the upstream rate limit as the physical ceiling.

---

## 2. Safe Structural Pruning (`half` + Chesterton's Fence)

- **User's Problem**: *"This TypeScript billing service is drowned in pass-through wrappers and dead files—cut it down safely."*
- **Scope (`L1`)**: `src/billing/` (`14,200` code-only LOC via `tokei`, `312` green tests, clean `tsc --noEmit`).
- **Timid Trap**: Blindly deleting everything `knip` reports, removing tests/comments to inflate line cuts, or merging tenant-scoped middleware into one big handler.
- **Delusional Reframe**: Cut `50%` of non-test, non-generated production code lines with zero broken HTTP, webhook, cron, or tenant contracts.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: `tokei` `Code` column excluding tests, comments, blanks, and migrations + `tsc --noEmit` + full contract suite (`312` tests).
  - *(b) Preserved Contract*: Full reachability check across `.github/`, `Dockerfile*`, `package.json` scripts, webhook paths, and dynamic `import()`; identical auth/tenant/transaction checks before collapsing layers.
  - *(c) Anti-Gaming Rules*: Zero deleted contract tests, zero `any`/`@ts-ignore`, zero single-line statement packing.
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: Reachability grep catches a Stripe webhook handler (`routes/webhooks/stripe.ts`) and a `.github/workflows` cron script flagged by `knip` (`Uncertain — keep & flag` / kept). Three cohesive cuts remove retired `v1` branches (`-2,140` LOC), 4 genuine pass-through `Facade` wrappers (`-2,320` LOC), and custom helpers replaced by `structuredClone` (`-1,080` LOC): `14,200 -> 8,660` code LOC (**`-39.0%`**). The loop stops honestly at the essential domain/tenant boundary floor instead of eroding auth isolation to hit `50%`.
  - *Anti-Gaming Failure*: Deleting JSDoc comments, dropping 60 tests, and disabling `strict: true` hits `-52%` on `wc -l` while silently introducing an unguarded cross-tenant read.

---

## 3. Bug-History Elimination (`bug-props` + Messy Git & Mutant Gate)

- **User's Problem**: *"Make sure none of our historical CSV, pagination, webhook, or discount bugs ever regress again."*
- **Scope (`L1`)**: `src/core/` parser, pagination, and billing modules on a shallow squash-merged repository.
- **Timid Trap**: Copying 4 literal example values from PR titles into `expect(...)` unit tests, or running `git log -n 100` on squash-merged `wip` history and giving up.
- **Delusional Reframe**: Convert every historical failure class into universal property tests proven to fail on single-line bug mutants within CI time limits.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: Noise-filtered git mining (`--no-merges`, `--stat`, fallback to regression test diffs and `CHANGELOG` when commit messages are noisy) -> native `fast-check` properties capped at `<= 2 s/prop` (`<= 10 s` total) with pinned seeds.
  - *(b) Preserved Contract*: Zero flakes across repeated seeded runs; exact coverage of all mined failure classes.
  - *(c) Anti-Gaming Rules*: Every new property must **fail with a shrunk counterexample** against a temporary revert or single-line scratch mutant; no tautologies (`f(x) == f(x)`), no `Math.random()`/`Date.now()`.
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: 5 properties (CSV quote/CRLF roundtrip, cursor partition conservation across ties, duplicate webhook idempotency, discount conservation `0 <= final <= price`, UTC/DST total order) each fail on scratch single-line mutants (`off-by-one`, missing dedupe guard, rounding drift) and run in `3.4 s` total.
  - *Anti-Gaming Failure*: Skipping the mutant gate shipped an over-filtered `fc.pre(...)` property that silently skipped malformed inputs and passed even with the CSV bug re-introduced.

---

## 4. Implicit Invariants & Race Hunting (Native-First vs. Prover Rabbit Hole)

- **User's Problem**: *"Audit our escrow wallet (`AUTHORIZED -> CAPTURED | VOIDED`)—prove its invariants or find counterexamples."*
- **Scope (`L1`)**: `src/wallet/escrow.ts` and ledger SQL queries (TypeScript + Postgres repo; no external solvers pre-installed).
- **Timid Trap**: Reading `if (balance < amount) throw` and declaring invariants "proven by inspection", OR wasting 30 minutes installing Java/TLA+/Z3 unprompted.
- **Delusional Reframe**: Exhaustively attack every Tier-1 money, state, and concurrency invariant to produce either a counterexample trace or a code-bound proof.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: Tier-1 inventory (ledger conservation, fee split remainder, terminal exclusivity, tenant isolation) tested via native strict `tsc`, DB `CHECK`/`UNIQUE` constraints, and a 45-line `fc.asyncModelRun` concurrent interleaving harness.
  - *(b) Preserved Contract*: Exact verdict split (`Proven (in code)` vs `Proven (abstract model only; code binding via <check>)`), plus all existing API signatures.
  - *(c) Anti-Gaming Rules*: Zero unprompted prover installs, zero prose-only "proven" claims.
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: `fc.asyncModelRun` surfaces a 3-step concurrent `capture()` + `void()` TOCTOU race and a 3-way remainder-loss bug (`101 / 3 -> 99` cents) in `4 s` natively. Fixed via atomic `UPDATE ... WHERE status = 'AUTHORIZED' AND version = $v` (`Proven (in code)` via DB conditional update test; `Counterexample found` -> fixed + pinned regression seed for fee remainder). Gateway webhook clock skew is recorded as `Guarded assumption` with a monotonic sequence table.
  - *Anti-Gaming Failure*: Hand-transcribing an idealized TLA+ spec assuming "atomic transitions" while production code lacked `WHERE version = $v` claimed `Proven` on a broken implementation.

---

## 5. Flaky, Slow CI & Test Suite (`10x` Flake-Free Loop)

- **User's Problem**: *"Our backend test suite takes 4 minutes and fails randomly twice a day."*
- **Scope (`L1`)**: `tests/integration/` + `vitest.config.ts`.
- **Timid Trap**: Adding `--runInBand` (serializing tests) and `retry(3)` or longer `sleep()` waits to hide flakes.
- **Delusional Reframe**: Run the full build + typecheck + test suite `10x` faster (`< 25 s`) with **zero** failures across 10 consecutive parallel, shuffled-order runs.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: Timed `tsc --noEmit && vitest run` plus `10` consecutive `--sequence.shuffle --pool=threads` runs.
  - *(b) Preserved Contract*: Test count `>=` baseline (`312` tests), full semantic assertions intact.
  - *(c) Anti-Gaming Rules*: `0` new skips (`it.skip`), `0` retry masking, `0` weakened assertions.
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: Monotonic timing spans attribute `68%` to per-file container DB wipes and `24%` to `sleep(250)` polling + barrel imports. Switching to per-test SQL transaction savepoints, fake timers, and direct module imports cuts runtime `242 s -> 18.4 s` (**`13.1x`**), passing `10/10` parallel shuffled runs (`0` flakes).
  - *Anti-Gaming Failure*: Adding `retry: 3` and `--maxWorkers=1` dropped flake rate visually while pushing wall time to `6m 10s` and masking a shared-singleton race.

---

## 6. Crash & Retry Idempotency Under Fault Injection

- **User's Problem**: *"Payment webhook retries and mid-job crashes sometimes double-charge or leave orders stuck in `PROCESSING`."*
- **Scope (`L1`)**: `src/workers/payout-processor.ts`.
- **Timid Trap**: Wrapping downstream API calls in `try { retry(3) }` without atomic state transitions or idempotency keys.
- **Delusional Reframe**: Crash at any I/O boundary, fail every dependency, and deliver every webhook twice — prove **zero** double-writes, **zero** torn files, and **zero** stuck states.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: Deterministic local fault-injection harness injecting duplicate/out-of-order events, `429`/`500`/timeout faults, mid-write process kills, and expired worker leases over `200` seeded scenarios.
  - *(b) Preserved Contract*: Final ledger balances match exact once-only execution; completed receipts remain recoverable after restart.
  - *(c) Anti-Gaming Rules*: Faults must run across real serialization and DB/file commit boundaries (no bypassing persistence).
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: Replay exposes a non-atomic JSON checkpoint write and missing unique idempotency constraint; fixed via transactional outbox + unique `idempotency_key` + atomic `temp+fsync+rename` + lease reaper (`0/200` double-writes or stuck states).
  - *Anti-Gaming Failure*: Mocking the storage client with an in-memory `Map` hid torn partial writes and non-unique constraint races.

---

## 7. Making Illegal States Unrepresentable at Domain Boundaries

- **User's Problem**: *"Quiz question payloads keep crashing UI components because missing fields slip past JS parsers."*
- **Scope (`L1`)**: `lib/question-model.ts` + `lib/*-question-parser.js` (pre-existing dirty edits in `app/globals.css` isolated and untouched).
- **Timid Trap**: Scattering `q.options?.length ?? 0` optional-chaining checks across 15 components.
- **Delusional Reframe**: Make invalid domain states and unchecked external JSON unrepresentable at compile time — `0` new `any`, `0` unchecked parser boundaries.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: Strict `tsc --noEmit` (`0` new `any`/`@ts-ignore`) + negative `@ts-expect-error` compile tests rejecting illegal cross-variant payloads + boundary fuzz test on malformed JSON.
  - *(b) Preserved Contract*: All `22` existing unit tests and valid fixture outputs remain identical; dirty UI files untouched.
  - *(c) Anti-Gaming Rules*: No `as unknown as T` casts, no relaxing `tsconfig.json`.
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: Replaces the optional-field soup interface with a discriminated union (`multiple-choice | ordered-response | hotspot | matching`) and a single Parse-Don't-Validate edge decoder, catching 3 silent parser field mismatches at compile time and removing 14 defensive runtime fallbacks.
  - *Anti-Gaming Failure*: Adding `as Question` at parser exits satisfied `tsc` without validating external JSON, crashing at runtime on malformed inputs.

---

## 8. Off-Menu Target: Container Image & Cold-Boot Footprint (`custom-target`)

- **User's Problem**: *"Our Node service Docker image is `1.42 GB` and takes `9.1 s` to cold-start on autoscaling."*
- **Scope (`L1`)**: `Dockerfile` + `.dockerignore` + startup entrypoint.
- **Timid Trap**: Refusing because container footprint isn't a classic perf/LOC prompt, or deleting random logs inside the repo.
- **Delusional Reframe**: Cut compressed image footprint by `10x` (`< 150 MB`) and container cold-boot latency by `5x` with full runtime TLS and E2E parity.
- **Locked 3-Part Oracle**:
  - *(a) Objective Check*: `docker image inspect` size + fresh container cold-boot-to-`/healthz` monotonic timer.
  - *(b) Preserved Contract*: Full E2E suite + outbound TLS webhook + timezone/native-addon check run *inside* the built image.
  - *(c) Anti-Gaming Rules*: No stripping required CA certs/`tzdata`, no lazy runtime downloads on startup.
- **Verified Outcome vs. Anti-Gaming Failure**:
  - *Verified*: Multi-stage build + distroless/slim runtime + `.dockerignore` + pruning build-only `devDependencies`, C++ headers, and test fixtures shrinks image `1.42 GB -> 118 MB` (**`12.0x`**) and cold boot `9.1 s -> 1.4 s` (**`6.5x`**) with all TLS/E2E container checks passing.
  - *Anti-Gaming Failure*: Switching to an empty base image without `ca-certificates` hit `82 MB` and passed mocked unit tests, then crashed on the first live HTTPS webhook inside the container.

---

## Stage-4 Gate: Subjective Requests Without an Oracle

- **User's Problem**: *"Make our codebase 10x cleaner and 10x better developer experience."*
- **Stage-4 Action**: Do **not** start editing. Explicitly explain that *"10x cleaner"* and *"better DX"* have no objective, ungameable automated pass/fail oracle, and propose concrete, quantifiable re-anchors (e.g., *"Cut build+test cold loop from 90s to <10s across 10 runs"* or *"Eliminate all `any` casts and unvalidated JSON parses in `src/api/`"*) before making any code change.
