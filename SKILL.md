---
name: delusional-prompts
description: "Break out of default thinking, then prove the result. Use when the obvious answer is not good enough: the user is stuck, wants a fundamentally different approach ('think differently', '跳脫框架', '換個思路', '大膽思考'), or wants an order-of-magnitude, structural, or zero-tolerance jump: drastic speedups or CI loops ('100x faster', '數量級加速'), slashing bloat ('delete half', '安全砍半'), killing whole bug classes ('防回歸'), or hardening retries, states, and invariants ('消除非法狀態', '找反例'). Exposes inherited assumptions, forks rival approaches, and locks an ungameable oracle before editing. Do NOT use for small features/PRs, routine single-bug fixes (oma-debug), readability-only refactors (oma-refactor), browser CWV audits (web-perf), AppSec scans (security-*), review-only QA (oma-qa), or plain delegation (up-to-you)."
license: MIT
compatibility: Works with Agent Skills-compatible clients (Codex, Claude Code, Antigravity, Orca). Requires local repo tools for benchmarks, tests, and verification.
metadata:
  author: Rufus Hsu
  version: "0.3.0"
  homepage: https://github.com/rufushsu9987/delusional-prompts
---

# Delusional Prompts

## Core Principle

Your first idea is the most common answer, not the best one. It inherits every assumption already in the code, the prompt, and your training. Asking for "bolder" ideas only yields a louder version of it.

So do not try to be creative. **Find the assumption everyone is obeying, check whether anything enforces it, and build the world where it is false.** Then try to kill that world with evidence. Be delusional about the approach and ruthless about the proof.

## Guardrails

1. **Think wide, edit narrow**: Question anything, including the task itself. Edit only the authorized scope: by default **one** hot path, module, or contract (`L1`); a subsystem (`L2`) or the whole repo (`L3`) needs explicit authorization.
2. **Verify before editing**: Lock the oracle (Stage 4) before touching production code. Reading, measuring, and scratch probes are free.
3. **Isolate safely**: Run `git status --short` first, preserve dirty WIP, and work on a local branch (`git switch -c delusional/<target>`) or clean worktree.
4. **Never game metrics**: Never delete or weaken tests, skip edge cases, relax types (`any`, `@ts-ignore`, `# type: ignore`), code-golf, strip comments/migrations to inflate LOC cuts, or benchmark mocks.
5. **Gate external or destructive actions**: Ask before force-pushing, dropping data, migrating live schemas, breaking public contracts, or installing heavy toolchains.

## Break the Frame

### 1. Anchor Reality

- Measure the real entrypoint. Record pre-existing test, lint, and type failures and judge only by **delta**; never drift into fixing unrelated ones.
- On broad requests (`>50` files / `>10k` LOC), profile or triage first and lock the top 1–2 hotspots driving `>=60%` of the problem.

### 2. Expose the Frame

Work through these four moves and record them in a compact **Frame Card**. Techniques and a worked example: [references/reframing.md](references/reframing.md).

```text
Control:      <the first solution you would have shipped>
Real job:     <outcome someone needs, stated without naming the current mechanism>
Assumptions:  <each load-bearing belief -> LAW | CONTRACT | HABIT, with evidence>
Floor & gap:  <best result if only LAWs and CONTRACTs applied> vs <baseline>
```

- **Control**: Write your default answer down, then set it aside. It is the benchmark other ideas must beat, not a candidate to polish.
- **Real job**: Ask what breaks if this thing does not exist at all. Work nobody needs has an optimal cost of zero.
- **Assumptions**: List what the Control silently obeys. `LAW` = physics, math, or protocol. `CONTRACT` = a named caller, user, or regulation depends on it. `HABIT` = you looked and found neither. "It has always been this way" is a `HABIT`; "I did not check" is not a label. Breakthroughs come from deleting `HABIT`s.
- **Floor & gap**: Derive ambition from the gap instead of picking a round number. A gap of `200x` makes `3x` timid; a gap of `1.3x` means the design is near-optimal, so say so and ship the Control. For zero-tolerance goals, the floor is the failures that remain possible *by construction*.

If a `CONTRACT` is what holds the gap open, do not break it: report its price (*"allowing 5-minute staleness buys ~40x"*) and let its owner decide.

### 3. Fork Rival Worlds, Then Kill Them

- Generate **at least 3** worlds before judging any. Each must break a **different** assumption. Two ideas that break the same one are one idea; a different library or tuning value breaks none.
- Include one world that **removes the problem** instead of solving it, and one you expect to be wrong.
- For each, write `Breaks:` (assumption), `Must be true:` (its riskiest claim), and `Cheapest kill:` (a query, count, grep, or scratch spike that could disprove it in minutes).
- Run the kill probes against real data, cheapest first. Drop worlds on **evidence**, never because they feel strange, risky, or unlike the codebase.
- Pick the survivor with the best verified upside. If the Control wins, ship it and say so: novelty is not a result.

When the user asked only for thinking, direction, or a design decision, **stop here**: deliver the Frame Card, surviving and killed worlds with their evidence, a recommendation, and the next cheapest probe. Label anything unprobed as a guess. No code edits.

## Prove It

### 4. Lock a 3-Part Hard Oracle (Before Any Edit)

See [references/oracle-design.md](references/oracle-design.md) for recipes by problem type.

- **(a) Objective check**: Automated pass/fail or metric on the real user-named entrypoint or artifact, never a detached micro-path.
- **(b) Preserved contract**: Outputs, ordering, error semantics, side effects, dynamic/CI callers, and auth, tenant, or transaction boundaries.
- **(c) Anti-gaming rules**: The specific shortcuts that are invalid for this run.

For subjective goals (*"10x cleaner"*), ask what would be observably different if it were achieved, and propose 2–3 measurable targets. Do not edit code until one is anchored to an oracle.

### 5. Bet, Revert, or Climb

Before each bet, emit a 5-line **Hypothesis Card**:

```text
Baseline:             <measured entrypoint metric, code-only LOC, or Tier-1 risk>
Dominant Cause:       <measured phase/bloat/race @ file:line>
First-Principles Bet: <single structural shift, and the assumption it breaks>
Theoretical Floor:    <LAW or CONTRACT limit from the Frame Card>
Stop-Loss:            <revert rule and max attempts>
```

- Apply **one** bet per step against fast targeted checks; save full-suite runs for baseline, milestones, and exit. **Revert** a failed bet before trying the next.
- **Declared valley**: Some structural bets must get worse before they get better. Allow this only if the card names, *in advance*, the expected regression, the checkpoint that must turn green, and a step limit. Miss the checkpoint and revert the entire valley. No retroactive valleys.
- **Climb, do not grind**: After **2** consecutive low-yield bets (`<2x` perf or `<15%` safe LOC cut), stop tuning. Name the assumption **both bets shared**: that is the real frame. Add it to the Frame Card and re-fork **once** from Stage 3.
- **Stop-Loss**: Go to Stage 6 and report the ceiling after **2** broken harness runs, **2** more low-yield bets following the climb, or immediately if the shared assumption is a `LAW` or `CONTRACT`.

### 6. Audit & Honest Ceiling

- **Delta**: Full suite shows `0` new skips, weakened checks, or unapproved type suppressions.
- **Detection power**: New properties/checks must **fail with a shrunk counterexample** against a temporary revert or scratch mutant.
- **Chesterton's Fence**: Before deleting, verify reachability across `.github/`, `Dockerfile*`, configs, scripts, webhooks, and dynamic imports; mark ambiguous items `Uncertain — keep & flag`.
- **Honesty**: Separate cold-start from steady-state, count code-only LOC, and separate **`Proven (in code)`** from **`Proven (abstract model only; code binding via <check>)`**.

Leave a single-command reproducible harness, cohesive revertible commits, and this scorecard:

```markdown
## Deliverable Scorecard
- **Scope**: <L1/L2/L3 target and branch>
- **Frame Broken**: <assumption deleted, and why it was only a HABIT>
- **Before vs After**: <measured baseline -> verified outcome, vs the Control where measured>
- **Worlds Killed**: <rival -> evidence that killed it>
- **Oracle & Repro Command**: `<exact command>`
- **Preserved Contracts**: <equivalence checks, boundaries, test/type delta>
- **Ceiling / Trade-offs**: <remaining gap, the LAW or CONTRACT holding it, price of relaxing it>
```

## Composability & Restraint

- **With `up-to-you`**: It governs decision autonomy; this skill governs framing and verification. Plain delegation never triggers this skill.
- **With `/swarm`**: Stay single-agent at `L1`. At `L2`/`L3`, fork worlds in **isolated contexts that cannot see the Control or each other** (shared context converges on one idea), race them in `workspace:"share"` copies on one frozen baseline, and keep the verifier separate from the author.
- **Proactive restraint**: Never hijack an ordinary task into an unrequested rewrite. Finish it, then optionally add a 1-line **10x Opportunity** note.

## References

- [references/reframing.md](references/reframing.md) — Assumption-hunting questions, world-forking operators, fake-breakthrough traps, and a worked example. Read at Stage 2, or when every idea looks alike.
- [references/oracle-design.md](references/oracle-design.md) — Oracle archetypes, reachability/mutation/proof-cost ladders, and failure traps. Read at Stage 4.
- [references/examples.md](references/examples.md) — Full-engine instantiations across classic and novel problems.
