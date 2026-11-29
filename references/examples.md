# Calibration Examples

Good-vs-bad calibration examples across all four `delusional-prompts` modes, contrasting verified engineering wins against metric-gaming anti-patterns.

## Table of Contents

- [Mode 1 (`100x`): Architectural Win vs. Benchmark Cheating](#mode-1-100x-architectural-win-vs-benchmark-cheating)
- [Mode 1 (`100x`): Honest Physical Ceiling Calibration](#mode-1-100x-honest-physical-ceiling-calibration)
- [Mode 2 (`half`): Structural Pruning vs. Metric Gaming](#mode-2-half-structural-pruning-vs-metric-gaming)
- [Mode 3 (`bug-props`): Universal Properties vs. Point Regression Tests](#mode-3-bug-props-universal-properties-vs-point-regression-tests)
- [Mode 4 (`invariants`): Formal Proof and Counterexample Hunting vs. Hand-Waving](#mode-4-invariants-formal-proof-and-counterexample-hunting-vs-hand-waving)

---

## Mode 1 (`100x`): Architectural Win vs. Benchmark Cheating

**Scenario:** An invoice export endpoint takes `12.4 s` (p95) to export `10,000` line items. User asks: *"Make this 100x faster."*

### Bad (Metric Gaming / Micro-Tweaks)

- Skips building a seeded end-to-end benchmark; times only a warm in-memory helper function on `10` rows.
- Removes schema validation and null checks on input rows to shave milliseconds.
- Replaces `array.map()` with manual `for` loops and reports `1.3x` local gain, or measures cached repeat hits and claims `200x`.
- Breaks field ordering or drops floating-point rounding consistency without checking output equivalence.

### Good (Verified Architectural Win)

1. **Baseline & Profile**: Builds a deterministic seeded Postgres + HTTP benchmark (`10,000` rows, warmup + 20 measured runs). Flamegraph and SQL query log show `71%` wall time in N+1 item-tax queries, `21%` recompiling the JSON validator per row, and `6%` buffering the full JSON string in memory.
2. **Architectural Fix**:
   - Replaces `10,000` per-item queries with one `JOIN` + `ANY($1)` batch query.
   - Hoists validator compilation to module startup.
   - Streams NDJSON rows directly through a buffered writer instead of building an intermediate object array.
3. **Equivalence & Result**: Differential test confirms byte-identical normalized records against the original endpoint on `10,000` seeded fixtures plus edge cases; full test suite passes. Verified p95 drops `12.4 s -> 98 ms` (**`126.5x`** speedup), peak heap drops `410 MB -> 28 MB`.

---

## Mode 1 (`100x`): Honest Physical Ceiling Calibration

**Scenario:** A CLI bulk-syncs `500` records to a third-party REST API lacking a batch endpoint. User asks: *"Make this 100x faster."*

### Bad

- Mocks the third-party HTTP server in the benchmark to report a fake `150x` speedup.
- Disables TLS verification or drops retry/rate-limit handling, causing silent 429 failures in production.

### Good

1. **Baseline & Profile**: Sequential requests take `62.0 s` (`~124 ms` per TLS+HTTP roundtrip).
2. **Architectural Fix**: Adds HTTP/2 connection reuse + bounded concurrent worker pool (`concurrency=16` respecting API rate limits) and local diffing to skip unchanged records.
3. **Honest Ceiling Report**: End-to-end sync drops `62.0 s -> 4.3 s` (**`14.4x`**). Report explains the exact floor: upstream enforces a single-item endpoint with a `20 req/s` token bucket and `~90 ms` WAN RTT, capping achievable wall-time reduction below `100x` without an upstream batch API.

---

## Mode 2 (`half`): Structural Pruning vs. Metric Gaming

**Scenario:** A TypeScript service has `14,200` non-test LOC across `118` files, carrying retired v1 API compatibility layers, single-implementation factories, and custom utility helpers. User asks: *"Delete half the codebase without breaking anything."*

### Bad (Metric Gaming / Code-Golfing)

- Deletes unit tests, JSDoc comments, and TypeScript interfaces to inflate deleted line counts.
- Disables `strict: true` in `tsconfig.json` and replaces explicit error handling with `any` casts.
- Compresses multi-line logic into unreadable nested ternaries and 220-character single lines.
- Quietly removes legacy CLI flags or HTTP error codes still expected by callers.

### Good (Verified Structural Cut)

1. **Baseline**: Records `tokei` non-test LOC (`14,200` across `118` files), `npm test` (`312` passing), `tsc --noEmit` (clean), and all public HTTP routes, exported SDK types, and CLI flags.
2. **Incremental Verified Cuts** (6 cohesive commits on branch `delusional/half-cleanup`, running `tsc --noEmit && npm test` after each):
   - Delete dead code and retired `ENABLE_LEGACY_V1` branches identified by `knip`: `-2,350` LOC.
   - Collapse 4 pass-through `Controller -> Facade -> Service -> Store` layers and single-implementation `RepositoryFactory` wrappers: `-3,180` LOC.
   - Replace custom `retryWithBackoff`, `deepClone`, and `parseDuration` helpers with `structuredClone` and existing workspace dependencies: `-1,120` LOC.
   - Merge 3 duplicate pagination/validation modules into one shared helper: `-620` LOC.
3. **Result**: `14,200 -> 6,930` non-test LOC (`-51.2%`), `118 -> 54` files, `3` unused npm packages removed. All `312` contract/behavior tests remain intact and passing with strict TypeScript enabled.

---

## Mode 3 (`bug-props`): Universal Properties vs. Point Regression Tests

**Scenario:** Git history shows 9 past bug fixes: CSV quote escaping, overlapping cursor pagination, duplicate webhook delivery charging twice, negative discount overflow, and DST timestamp sort inversion. User asks: *"Turn every bug we've ever fixed into a property test."*

### Bad

- Never runs `git log`; invents 3 generic smoke tests.
- Copies exact failing literals from PR titles (`expect(parseCsv('"a,b"')).toEqual(['a,b'])`) and calls them property tests.
- Uses random generators without checking whether the property would actually catch the original bug if reverted.

### Good

1. **Git History Mining**: Runs `git log --grep='fix\|bug\|regression' -i --stat`, inspects the 9 commits, and clusters them into 5 failure classes.
2. **Generalized Properties** (using `fast-check` / `hypothesis` / `rapid`):
   - *CSV quoting* -> **Roundtrip**: for arbitrary `string[][]` containing quotes, commas, CRLF, and Unicode, `parseCsv(formatCsv(rows))` equals `rows`.
   - *Cursor pagination* -> **Partition conservation**: concatenating pages of any `pageSize >= 1` over arbitrary timestamp-tied items yields the exact sorted set with zero duplicates or gaps.
   - *Webhook retries* -> **Idempotency**: replaying any permutation of duplicate webhook events yields identical final ledger balances as deduplicated once-only delivery.
   - *Discounts* -> **Conservation & bounds**: for any `price >= 0` and valid coupon list, `0 <= finalPrice <= price` and `discountApplied + finalPrice == price`.
   - *Timestamp sort* -> **Total-order & DST stability**: UTC instant ordering matches ISO-8601 epoch comparison across DST transitions.
3. **Detection Power Check & Ledger**: Temporarily reverts each historical bug in a scratch check to verify the corresponding property fails with a shrunk counterexample, restores the fix, commits deterministic regression seeds, and delivers the Commit -> Property -> Result traceability table.

---

## Mode 4 (`invariants`): Formal Proof and Counterexample Hunting vs. Hand-Waving

**Scenario:** An escrow wallet tracks `PENDING -> AUTHORIZED -> CAPTURED | VOIDED` states with per-tenant balances and partial captures. User asks: *"Find all implicit invariants, formally prove them or find counterexamples."*

### Bad

- Reads `wallet.ts`, sees `if (balance < amount) throw`, and writes: *"Balance non-negativity and valid transitions are proven by code inspection and 6 passing unit tests."*
- Misses concurrent `capture()` + `void()` TOCTOU races and integer rounding drift when splitting fees across partial captures.

### Good

1. **Implicit Invariant Inventory**: Lists 6 invariants (non-negative available balance, conservation `held + available == totalDeposits - totalCaptured`, terminal-state immutability, single-terminal-outcome exclusivity, integer fee rounding conservation, tenant isolation on queries).
2. **Strongest Checks & Verdicts**:
   - *Discount/fee split conservation*: Encoded in Z3 (`z3-solver`) over 64-bit integer cents -> **Counterexample found** for `amount = 101, parts = 3` (`33 + 33 + 33 != 101` losing `2` cents on partial capture). Fixed via remainder-to-final-capture allocation and re-verified in Z3 -> now **Proven** for `0 <= amount <= 10^12, 1 <= parts <= 100`.
   - *Terminal-state exclusivity (`CAPTURED` vs `VOIDED`)*: Checked via TLA+ / `rapid.StateMachine` concurrent interleaving -> **Counterexample found** (3-step concurrent trace: Actor A reads `AUTHORIZED`, Actor B reads `AUTHORIZED` and commits `VOIDED`, Actor A commits `CAPTURED` without version guard). Fixed using atomic `UPDATE ... WHERE status = 'AUTHORIZED' AND version = $v`; bounded model check passes across `N <= 3` concurrent actors -> **Proven** (under atomic row-lock assumption).
   - *External payment webhook ordering*: Cannot formally constrain remote gateway clock skew -> **Guarded assumption** (enforced monotonic sequence check + idempotency key table + runtime alert assertion).
3. **Delivery**: Outputs the complete Invariant Ledger (`Invariant | Location | Verdict | Evidence / Scope / Fix`) with committed Z3 script, model check, and regression property test for every counterexample discovered.
