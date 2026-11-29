---
name: delusional-prompts
description: "High-leverage engineering breakthroughs beyond timid incremental tweaks ('delusional prompts'). Triggers naturally whenever the user wants an order-of-magnitude, structural, or zero-tolerance jump backed by hard verification: drastic speedups, profiling, or CI/build loops ('100x faster', '數量級加速'), slashing dead layers/bloat ('delete half', '安全砍半', '大幅瘦身'), turning bug classes into property/automated checks ('防回歸'), hardening flaky retries, illegal states, or invariants ('消除非法狀態', '找反例'), or any ambitious quantifiable goal. Reframe first, lock an ungameable oracle before editing, and isolate safely. Do NOT use for small features/PRs, routine single-bug fixes (oma-debug), readability-only refactors (oma-refactor), browser CWV audits (web-perf), threat-model/AppSec scans (security-*), review-only QA (oma-qa), or plain delegation (up-to-you)."
license: MIT
compatibility: Works with Agent Skills-compatible clients (Codex, Claude Code, Antigravity, Orca). Requires local repo tools for benchmarks, tests, and verification.
metadata:
  author: Rufus Hsu
  version: "0.2.0"
  homepage: https://github.com/rufushsu9987/delusional-prompts
---

# Delusional Prompts

## Core Principle

Timid goals keep agents trapped in local-minima patches. Pair an **Extreme Reframe**—a target impossible to hit via cosmetic tweaks—with an **Ungameable Verification Loop** locked *before* touching production code.

## Non-Negotiable Guardrails

1. **Verify before editing**: Lock a repeatable benchmark, equivalence check, property/mutant gate, or type/state oracle before editing production code.
2. **Isolate safely**: Check `git status --short` first. Work on a local branch (`git switch -c delusional/<target>`) or clean sibling worktree, and explicitly preserve dirty WIP before starting.
3. **Never game metrics**: Never delete or weaken tests/assertions, skip edge cases, relax types (`any`, `@ts-ignore`, `# type: ignore`), code-golf readability, strip comments/migrations to inflate LOC cuts, or swap in toy/mocked benchmarks.
4. **Report ceilings honestly**: When physical I/O, external limits, or essential domain complexity cap the gain, stop cleanly and report the exact bottleneck and highest verified result.
5. **Gate external or destructive actions**: Stop and ask before force-pushing, dropping data, migrating live schemas, breaking public contracts without approval, or installing heavy unrequested external toolchains.

## The Universal 6-Stage Engine

### 1. Anchor Scope & Reality (`L1` Default)

- Lock onto **one** hot path, module, or contract (`L1`) before deep repo reads; escalate to `L2` (subsystem) or `L3` (repo-wide) only when explicitly authorized.
- On broad repo requests (`>50` files / `>10k` LOC), profile or triage first and lock the top 1–2 hotspots driving `>=60%` of the problem.
- Record baseline failing tests, lints, and type errors up front to judge strictly by **delta**—never drift into fixing unrelated pre-existing issues.

### 2. Delusional Reframe (Break the Local Minimum)

- Explicitly name the **timid incremental trap** (micro-tweaking loops, patching `foo?.bar ?? ""`, wrapping calls in `retry(3)`, copying one literal regression test, or guessing hotspots from code reading).
- Reframe the goal into an **extreme, first-principles target**—a `10x–100x` metric jump, a `50%` structural cut, zero-tolerance crash/flake elimination, or adversarial falsification—that forces questioning architecture, data structures, boundaries, or state models.

### 3. Lock a 3-Part Hard Oracle (Before Any Edit)

Define and verify all three parts before touching production code (see [references/oracle-design.md](references/oracle-design.md)):

- **(a) Objective Automated Metric / Pass-Fail Check**: Anchored on the real user-named entrypoint, build artifact, or executable boundary—never a detached synthetic micro-path.
- **(b) Preserved Contract**: Snapshotted outputs, ordering, error semantics, side effects, dynamic/CI callers, and auth, tenant, or transaction boundaries.
- **(c) Explicit Anti-Gaming Rules**: Concrete shortcuts declared invalid for the run.

Refuse or narrow purely subjective goals (e.g., *"make this 10x cleaner"*) that cannot be anchored to an objective automated oracle before editing code.

### 4. Hypothesis Card & Single-Bet Revert Loop

Before each structural bet, emit a 5-line **Hypothesis Card**:

```text
Baseline:             <measured entrypoint metric, code-only LOC, or Tier-1 risk>
Dominant Cause:       <measured phase/bloat/race @ file:line>
First-Principles Bet: <single algorithmic, architectural, boundary, or type shift>
Theoretical Floor:    <physical, protocol, or essential domain limit>
Stop-Loss:            <revert rule and max attempts before ceiling report>
```

- Apply **one** structural bet or cohesive cut per step against fast targeted unit/type/contract checks (saving full-suite runs for baseline, milestones, and final exit).
- If a bet fails the oracle or regresses, **revert immediately** before testing the next idea—never stack unverified rewrites.
- **Trip Stop-Loss** after **2** broken harness runs or **2** consecutive low-yield bets (`<2x` perf gain or `<15%` safe LOC cut) and jump to Stage 6 to report the measured ceiling.

### 5. Anti-Gaming & Reality Audit

- **Full delta check**: Re-run full-suite delta verification (`0` new skips, `0` weakened checks, `0` unapproved type suppressions).
- **Detection-power proof**: Prove newly added properties/checks **fail with a shrunk counterexample** against a temporary revert or scratch mutant—never ship tautologies.
- **Chesterton's Fence**: Verify reachability beyond static dead-code tools across `.github/`, `Dockerfile*`, configs, scripts, webhooks, and dynamic imports; mark ambiguous items `Uncertain — keep & flag`.
- **Metric & proof honesty**: Separate cold-start vs steady-state metrics, count code-only LOC (excluding tests/comments/migrations), and separate **`Proven (in code)`** from **`Proven (abstract model only; code binding via <check>)`**.

### 6. Honest Ceiling & Reproducible Deliverable

Leave a single-command reproducible harness/test (pinned seeds, corpus, env notes) and cohesive revertible commits. Deliver a compact PR-ready Scorecard:

```markdown
## Deliverable Scorecard
- **Scope**: <L1/L2/L3 target and branch>
- **Reframed Target**: <extreme target vs timid trap avoided>
- **Before vs After**: <measured baseline -> verified outcome>
- **Oracle & Repro Command**: `<exact command>`
- **Preserved Contracts**: <equivalence checks, boundaries, test/type delta>
- **Ceiling / Trade-offs**: <physical/essential floor, assumptions, or next step>
```

## Composability & Restraint

- **With `up-to-you`**: `up-to-you` governs decision autonomy (safe reversible defaults without needless questions); `delusional-prompts` governs the verification contract (oracle-first, anti-gaming, stop-loss). Plain ambiguity delegation never triggers this skill.
- **With `/swarm`**: Stay single-agent at `L1`. At `L2`/`L3`, use `/swarm` for **Author/Verifier isolation** (verifier freezes the oracle, mutant gate, or reachability audit) or **parallel hypothesis racing** in `workspace:"share"` copies scored on one frozen baseline.
- **Proactive restraint**: During ordinary tasks, never hijack into an unrequested rewrite—finish cleanly and optionally add a 1-line **10x Opportunity** note proposing a separate `L1` branch.

## References

- [references/oracle-design.md](references/oracle-design.md) — Oracle archetypes, reachability/mutation/proof-cost ladders, and real-world failure traps.
- [references/examples.md](references/examples.md) — Instantiations of this universal 6-stage engine across classic and novel engineering problems.
