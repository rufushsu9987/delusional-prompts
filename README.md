# delusional-prompts

> **Your prompts should feel a little delusional.**

`delusional-prompts` is a **Universal High-Ceiling Engineering Engine** packaged as an Agent Skill—designed to escape conservative local-minima patches and drive order-of-magnitude breakthroughs backed by ungameable, automated verification loops.

[繁體中文說明](README.zh-TW.md)

## v0.2 Philosophy

Lauren Tan (`@poteto`)'s famous four prompts (*100x faster*, *delete half the codebase*, *bug history to property tests*, *formally prove invariants*) are **illustrative instantiations of one universal engineering loop**, not a closed menu of four magic spells:

1. **Reframe past conservative local minima** — Ordinary prompts invite timid micro-edits around existing layers. Setting an extreme, first-principles target forces the agent to challenge algorithmic complexity, architecture, boundaries, and failure models.
2. **Lock an ungameable 3-part verification oracle before editing** — Outrageous goals without verification produce reckless rewrites; outrageous goals paired with a fast, hard oracle (`objective metric/check + preserved contract + anti-gaming rules`) break local minima safely.
3. **Test one first-principles bet at a time with revert + stop-loss** — Isolate work on a scoped `L1` target, record a compact Baseline + Hypothesis Card, run one structural bet per verification step, revert failed bets immediately, and enforce a hard stop-loss on diminishing returns.
4. **Report honest metrics or the true ceiling** — Run anti-gaming and reality audits before finishing, and deliver a reproducible PR Scorecard reporting verified gains or the measured architectural, physical, or domain floor.

| | Conservative Incremental Prompting | `delusional-prompts` (v0.2 Engine) |
|---|---|---|
| Primary goal | Safe, localized tweaks inside existing layers | First-principles breakthroughs past local minima |
| Default blast radius | Unbounded or ad-hoc | Scoped `L1` hot path/module (`L2`/`L3` only when authorized) |
| Verification timing | Ad-hoc or after editing | **3-Part Hard Oracle** locked *before* editing |
| Iteration loop | Multi-file guesswork | One Hypothesis Card bet at a time with immediate revert & stop-loss |
| Quality & anti-gaming | Vulnerable to weakened tests or toy benchmarks | Reality audits: real entrypoints, Chesterton's Fence, mutant checks |
| Ceiling behavior | Stops quietly at modest gains | Honest bottleneck analysis + reproducible **PR Scorecard** |

## How the 6-Stage Universal Engine Works

```mermaid
flowchart LR
    A["Scope L1"] --> B["Delusional Reframe"]
    B --> C["3-Part Hard Oracle"]
    C --> D["Single-Bet Loop & Revert"]
    D -->|Fail or more headroom| D
    D -->|Verified or stop-loss| E["Anti-Gaming Audit"]
    E --> F["PR Scorecard / Honest Ceiling"]
```

1. **Scope `L1` (Anchor Reality)** — Default to a single hot path, module, or contract (`L1`) unless subsystem (`L2`) or repo-wide (`L3`) scope is explicitly authorized. Inspect `git status`, preserve pre-existing dirty WIP, work in a dedicated branch/worktree when appropriate, and record baseline passing/failing checks so progress is judged cleanly by delta.
2. **Delusional Reframe** — Explicitly name the timid incremental trap, then reframe the goal into a high-ceiling, first-principles target (10x–100x latency/CI speedup, 50% structural cut, zero-tolerance/impossibility constraint, or adversarial falsification) that micro-tweaks cannot reach.
3. **3-Part Hard Oracle (Before Production Edits)** — Lock:
   - **(a) Objective Automated Metric / Check** anchored on the real entrypoint or artifact;
   - **(b) Preserved Contract** (outputs, ordering, error semantics, side effects, dynamic callers, auth/tenant/transaction boundaries);
   - **(c) Explicit Anti-Gaming Rules** (no deleting/weakening tests, disabling type checks, faking mocks, or code-golfing).
   Purely subjective goals without a measurable oracle are narrowed to quantifiable targets or declined.
4. **Single-Bet Loop & Revert** — Write a 5-line **Hypothesis Card** (`Baseline | Dominant Cause @ file:line | First-Principles Bet | Theoretical Floor | Stop-Loss`), apply **one** structural bet per step against fast targeted verification, revert regressions immediately, and trip **Stop-Loss** after 2 broken harness runs or 2 low-yield bets.
5. **Anti-Gaming Audit** — Run full delta verification and stack-specific reality checks: separate cold-start vs steady-state and profile phases (`cold_start / io / serialize / cpu / alloc`), verify Chesterton's Fence reachability across `.github/`, Docker/k8s/cron, scripts, and dynamic imports before deleting code, verify property tests fail on an injected or reverted bug, and distinguish `Proven (in code)` from `Proven (abstract model only)`.
6. **PR Scorecard / Honest Ceiling** — Emit a compact, reproducible scorecard (`Scope`, `Reframed Target`, `Before vs After`, `Oracle & Repro Command`, `Preserved Contracts`, `Ceiling / Trade-offs`).

## Illustrative Instantiations

One universal 6-stage engine adapts to both classic `@poteto` goals and everyday quantifiable engineering challenges:

| Engineering Goal | Timid Trap | Delusional Reframe | Locked 3-Part Hard Oracle | Key Anti-Gaming Guard |
|---|---|---|---|---|
| **Latency / Throughput (`100x` perf)** | Tweaking loops or caching warm micro-helpers | *100x faster* end-to-end via O(N) algorithms, batching, streaming, or cold-start elimination | Real entrypoint benchmark (`cold_start` + `p50/p95/p99` + RSS) + differential output/side-effect equivalence | No synthetic toy mocks, silent normalization, or dropped error/validation paths |
| **Structural Pruning (`half` safe cuts)** | Deleting obvious unused locals while keeping 4 wrapper layers | *Delete 50%* of non-test code without breaking any contract or readability | Code-only LOC (`tokei` Code column) + full build/types/tests + public contract & dynamic reachability inventory | Chesterton's Fence grep across CI/Docker/scripts/dynamic imports; zero test deletion or code-golf |
| **Regression Classes (`bug-props`)** | Copying one literal failing case per ticket | *Turn every fixed bug class* into a fast shrinking property test | Git fix-class mining (or targeted synthesis on shallow git) + native property suite (`<= 2s/prop`) | Temporary revert / mutant check proving each property actually catches the bug |
| **Implicit Invariants (`invariants`)** | Prose review + unit-test optimism | *Formally prove or falsify* every implicit state, math, and boundary invariant | Native-first proof ladder (types/constraints -> stateful fuzz/interleaving -> optional SMT/TLA+) + explicit ledger | Never call unit tests "Proven"; split `Proven (in code)` vs `Proven (abstract model only)` |
| **Slow / Flaky CI & Test Loop** | Adding `sleep()` padding or serializing `--runInBand` | *10x faster build + tests* with **zero** flakiness across parallel shuffled runs | Timed cold+warm build/typecheck/test + `10` consecutive parallel & shuffled-order runs (`0` failures) | `>=` baseline test count; `0` new skips, sleep hacks, or weakened assertions |
| **Retry / Crash Idempotency** | Naive `try { retry(3) }` amplifying duplicate writes | *Crash at any I/O boundary & replay twice* with **zero** corruption or double-writes | Deterministic fault-injection + replay harness (duplicates, out-of-order, 429/500, mid-write crash, expired leases) | Assert `0` double-writes, `0` torn files, `0` stuck `IN_PROGRESS` states on real storage/state code |
| **Compile-Time Illegal States** | Defensive `foo?.bar ?? ""` and `as Foo` casts everywhere | *Make invalid states & untrusted boundaries unrepresentable* at compile time | Strictest native typechecker + negative compile tests (`@ts-expect-error` / `compile_fail`) + edge boundary fuzzing | `0` new `any` / `@ts-ignore` / `# type: ignore`; boundary decoders reject malformed input |
| **Custom Quantifiable Goals** | Vague "clean up image/startup/bundle" tweaks | *Cut Docker image `< 80 MB`* / *CLI cold start `< 50 ms`* / *zero-lock migration* | Custom 3-Part Hard Oracle (`metric + contract + anti-gaming` defined upfront) | Refuse or narrow purely subjective goals (*"make architecture cleaner"*) lacking an oracle |

## Natural Auto-Triggering & Boundaries

### Natural Auto-Triggering (No Magic Slogans Needed)

You do **not** need to invoke `$delusional-prompts` by name or quote specific catchphrases (though explicit invocations still work). Natural English and Traditional Chinese requests asking for an order-of-magnitude speedup, aggressive structural pruning, bug-class property tests, zero-flake test loops, crash/retry idempotency, compile-time boundary hardening, invariant proofs, or other ambitious quantifiable breakthroughs trigger the skill automatically.

### Negative Fences (When It Stays Out of the Way)

`delusional-prompts` intentionally defines strict negative boundaries so it never hijacks ordinary day-to-day engineering:

- **Small features, routine PRs, and cosmetic edits** — handled directly without spinning up a heavyweight breakthrough loop.
- **Routine single-bug fixes** (`oma-debug`) — fixing one specific broken bug stays with normal debugging.
- **Readability-only refactors** (`oma-refactor`) — renames, formatting, or extract-function cleanups without perf or LOC pruning targets stay out of scope.
- **Frontend Core Web Vitals / Lighthouse audits** (`web-perf`) — browser LCP/INP/CLS profiling stays with `web-perf`.
- **AppSec threat modeling & vulnerability scans** (`security-threat-model`, `security-best-practices`, `oma-deepsec`) — threat docs and security scanning remain with security skills.
- **Read-only QA reviews** (`oma-qa`) and **plain ambiguity delegation** (`up-to-you`).

During normal coding, the skill never hijacks an unrelated task into an unrequested rewrite—finish the task cleanly and at most note a 1-line **"10x Opportunity"** for a separate `L1` branch if a major bottleneck stands out.

## Composability

- **With `up-to-you`**: Clean separation of concerns—`up-to-you` governs **Decision Policy** (autonomously picking `L1` scope, branch name, native harness/library, and logging choices in `## Decisions made`), while `delusional-prompts` governs the **Verification Contract** (hard oracle first, anti-gaming, stop-loss, authorization gates). Plain `"up to you"` never triggers `delusional-prompts`.
- **With `/swarm`**: Stay single-agent at `L1` to keep token overhead low. Escalate to `/swarm` at `L2`/`L3` for two high-leverage patterns:
  1. **Author / Verifier Isolation** — A separate verifier locks and owns the equivalence oracle, caller-reachability check, or counterexample fuzzer so the author cannot weaken verification.
  2. **Parallel Hypothesis Racing / Sharded Mining** — Competing architectural bets run in `workspace: "share"` worktrees scored on one frozen baseline, or bug classes / invariant boundaries shard in parallel.

## Use

Trigger naturally with an ambitious quantifiable goal—or name `$delusional-prompts` explicitly—in English or Traditional Chinese:

```text
Our invoice export endpoint takes 12s at p95. Redesign the bottleneck from first principles to make it 100x faster—profile the real entrypoint first, keep outputs identical, and show before/after numbers or the physical floor.
```

```text
Our full test suite takes 4 minutes and flakes randomly in CI. Make the build and test loop 10x faster with zero flakiness across 10 consecutive parallel shuffled runs without skipping or weakening any assertions.
```

```text
Harden our checkout worker so crashing mid-I/O, timing out dependencies, and delivering every webhook twice causes zero double-charges or stuck states, backed by a deterministic fault-injection replay harness.
```

```text
把這個模組的結構性冗餘和過度抽象層大幅瘦身，在保留所有公開契約、動態呼叫點與嚴格型別檢查的前提下安全精簡，並用實際的程式碼行數前後對比驗證。
```

```text
把這個 repo 過去修過的 bug 類型全部轉成 property test，確保每個測試在人為還原錯誤時真的能抓到反例，並產出完整的追蹤表。
```

```text
Use $delusional-prompts to shrink our production Docker image below 80 MB while keeping every healthcheck, native extension, and runtime command working identically.
```

## Non-Negotiable Guardrails

- **Verify first, edit second**: Lock a reproducible 3-part hard oracle (objective metric/check, preserved contract, anti-gaming rules) before modifying production code.
- **Isolate safely & preserve dirty WIP**: Default to `L1` scope, check `git status` before branching/worktree isolation, preserve unrelated dirty edits, and judge checks by baseline delta.
- **Never game the metric**: Never delete or weaken tests/assertions, add `any`/`@ts-ignore`/`# type: ignore`, benchmark toy mocks, skip Chesterton's Fence reachability checks, write tautological properties, or code-golf readability.
- **Stop fast & report ceilings honestly**: Enforce the 2-strike stop-loss on broken harnesses or low-yield bets, and report measured architectural, physical, or irreducible-complexity floors honestly.
- **Respect authorization boundaries**: Stop and ask before unauthorized destructive data deletion, schema drops, breaking public contracts, external publication, or credentialed/production side effects.

## Install

This is intentionally a single-skill repository with `SKILL.md` at the repository root, so the Skills CLI can discover it without scanning a nested catalog.

### Current Codex skill paths

Current Codex local discovery uses `.agents/skills`, not `.codex/skills`:

| Scope | Codex location |
|---|---|
| Repository | `$REPO_ROOT/.agents/skills/<skill>/SKILL.md` |
| User / global | `$HOME/.agents/skills/<skill>/SKILL.md` |
| Administrator | `/etc/codex/skills/<skill>/SKILL.md` |

`$HOME/.codex/config.toml` is still the Codex configuration file, but `$HOME/.codex/skills` is not the current user-skill discovery path. See the [official Codex skills documentation](https://developers.openai.com/codex/build-skills).

### Orca with Codex and Claude Code

Orca runs the agent CLI you selected. Install the skill globally for both agents so every Orca worktree can use it:

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent codex \
  --agent claude-code \
  --yes \
  --copy
```

### Codex only

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent codex \
  --yes \
  --copy
```

### Claude Code only

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent claude-code \
  --yes \
  --copy
```

### Antigravity (`agy`)

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent antigravity \
  --yes \
  --copy
```

`--agent antigravity` directly installs to `$HOME/.gemini/config/skills/delusional-prompts`, covering both Antigravity and the `agy` CLI.

Use project scope instead by removing `--global` and running the command from the repository root (both Codex and Antigravity read `.agents/skills/delusional-prompts/SKILL.md` at project scope). The `npx -y` and `--yes` flags suppress npm and Skills CLI prompts; `--copy` avoids symlink-related issues in managed workspaces.

Verify a global installation:

```bash
npx -y skills@latest list --global

test -f "$HOME/.agents/skills/delusional-prompts/SKILL.md" \
  && echo "Codex: installed at $HOME/.agents/skills/delusional-prompts"

test -f "$HOME/.claude/skills/delusional-prompts/SKILL.md" \
  && echo "Claude Code: installed at $HOME/.claude/skills/delusional-prompts"

test -f "$HOME/.gemini/config/skills/delusional-prompts/SKILL.md" \
  && echo "Antigravity (agy): installed at $HOME/.gemini/config/skills/delusional-prompts"
```

For a project-scoped install, verify `.agents/skills/delusional-prompts/SKILL.md` from the repository root.

Codex detects skill changes automatically. In Codex CLI or the IDE extension, run `/skills` or type `$delusional-prompts` to verify that it is available. Restart Codex only if the new skill does not appear.

## Repository structure

```text
SKILL.md
agents/
└── openai.yaml
references/
├── oracle-design.md
└── examples.md
evals/
├── README.md
└── cases.yaml
scripts/
└── check_skill.py
```

The root `SKILL.md` is a lean universal kernel (`<= 180` lines). Oracle design patterns across problem archetypes live in [references/oracle-design.md](references/oracle-design.md), and before/after calibration instantiations live in [references/examples.md](references/examples.md), both loaded on demand.

## Validate

Run the dependency-free validator:

```bash
python3 scripts/check_skill.py
```

`check_skill.py` enforces the lean `SKILL.md` line cap (`<= 180`), `description` length (`<= 900`), `agents/openai.yaml` metadata (`short_description <= 64`), valid `references/` links (`oracle-design.md` and `examples.md`), and non-empty `evals/cases.yaml`.

The GitHub Actions workflow runs Skills CLI discovery plus project-scoped and global Codex installation smoke tests verifying `references/oracle-design.md` and `references/examples.md`. The global test asserts the current `$HOME/.agents/skills` location and rejects the legacy `$HOME/.codex/skills` path.

## Contributing

Contributions should strengthen the universal 6-stage engine, tighten oracle and anti-gaming discipline, or sharpen trigger boundaries and eval coverage without bloating the `SKILL.md` kernel. Behavioral or routing changes should include corresponding positive and negative evaluation cases.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Inspiration

Inspired by Lauren Tan (`@poteto`)'s viral post on *"delusional prompts"*—demonstrating that pairing audacious, seemingly unreasonable engineering targets with tight verification loops breaks agents out of conservative local minima.

## License

MIT © 2026 Rufus Hsu
