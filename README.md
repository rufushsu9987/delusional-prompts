# delusional-prompts

> **Your prompts should feel a little delusional.**

`delusional-prompts` is an Agent Skill that gets an agent **out of its default thinking** and then makes it **prove the result**. It finds the assumptions behind the obvious answer, builds rival approaches where those assumptions are false, and holds the survivor to an ungameable verification loop.

[繁體中文說明](README.zh-TW.md)

## v0.3 Philosophy

An agent's first idea is the most common answer, not the best one. Asking it to "be bold" only produces a louder version of the same idea. Lauren Tan (`@poteto`)'s famous four prompts (*100x faster*, *delete half the codebase*, *bug history to property tests*, *formally prove invariants*) work because each makes a default assumption untenable. This skill turns that effect into a repeatable procedure:

1. **Quarantine the default** — Write down the obvious solution as the *Control*. Other ideas have to beat it.
2. **Separate laws from habits** — Label every assumption `LAW`, `CONTRACT`, or `HABIT`. Breakthroughs come from deleting habits, and ambition comes from the measured gap to the real floor, not from a round number.
3. **Fork worlds, kill them with evidence** — Build at least 3 approaches that each break a *different* assumption, then try to disprove them cheaply. Strangeness is not a reason to drop one; data is.
4. **Prove the survivor** — Lock a 3-part oracle before editing, test one bet at a time, and when stuck, question the assumption the failed bets shared instead of tuning harder.

| | Conservative Incremental Prompting | `delusional-prompts` (v0.3) |
|---|---|---|
| First idea | Becomes the plan | Becomes the Control to beat |
| Constraints | Accepted as given | Labelled `LAW` / `CONTRACT` / `HABIT` with evidence |
| Ambition | Modest, or an arbitrary "10x" | Derived from the gap to the real floor |
| Alternatives | Variants of one idea | 3+ worlds, each breaking a different assumption |
| When stuck | Tune harder or give up | Climb once: break the assumption the failures shared |
| Blast radius | Unbounded or ad hoc | Think wide, edit narrow (`L1` by default) |
| Verification | After editing | **3-Part Hard Oracle** locked *before* editing |
| Ending | Stops quietly at modest gains | Scorecard with the remaining gap and what holds it |

## How the 6-Stage Engine Works

```mermaid
flowchart LR
    A["1. Anchor Reality"] --> B["2. Expose the Frame"]
    B --> C["3. Fork & Kill Worlds"]
    C -->|Thinking only| T["Direction + evidence"]
    C --> D["4. Hard Oracle"]
    D --> E["5. Bet / Revert"]
    E -->|2 low-yield bets: climb once| C
    E -->|Verified or stop-loss| F["6. Audit & Honest Ceiling"]
```

1. **Anchor Reality** — Measure the real entrypoint, preserve dirty WIP, and record existing failures so progress is judged by delta.
2. **Expose the Frame** — Fill in a **Frame Card**: `Control | Real job | Assumptions | Floor & gap`.
3. **Fork Rival Worlds, Then Kill Them** — For each world, state what it breaks, what must be true, and the cheapest probe that could disprove it. If you only asked for direction, the run ends here with no code edits.
4. **3-Part Hard Oracle (Before Production Edits)** — Lock an objective check on the real entrypoint, the preserved contract, and explicit anti-gaming rules. Subjective goals are translated into measurable targets first.
5. **Bet, Revert, or Climb** — One **Hypothesis Card** and one structural bet at a time. A bet may temporarily regress only as a *valley* declared in advance with a checkpoint. After 2 low-yield bets, re-fork once from the assumption they shared.
6. **Audit & Honest Ceiling** — Check for gaming, prove that new tests can fail, verify reachability before deletions, and deliver a **Scorecard**, including the price of relaxing any contract that holds the ceiling.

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

You do **not** need to invoke `$delusional-prompts` by name or quote specific catchphrases (though explicit invocations still work). Natural English and Traditional Chinese requests asking for an order-of-magnitude speedup, aggressive structural pruning, bug-class property tests, zero-flake test loops, crash/retry idempotency, compile-time boundary hardening, invariant proofs, or other ambitious quantifiable breakthroughs trigger the skill automatically. So does being stuck or asking for a fundamentally different approach; if you only want direction, it stops after the thinking half and edits nothing.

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

- **With `up-to-you`**: Clean separation of concerns—`up-to-you` governs **Decision Policy** (autonomously picking `L1` scope, branch name, native harness/library, and logging choices in `## Decisions made`), while `delusional-prompts` governs **Framing and the Verification Contract** (assumption hunting, hard oracle first, anti-gaming, stop-loss, authorization gates). Plain `"up to you"` never triggers `delusional-prompts`.
- **With `/swarm`**: Stay single-agent at `L1` to keep token overhead low. Escalate to `/swarm` at `L2`/`L3` for three high-leverage patterns:
  1. **Author / Verifier Isolation** — A separate verifier locks and owns the equivalence oracle, caller-reachability check, or counterexample fuzzer so the author cannot weaken verification.
  2. **Isolated World Forking** — Agents that cannot see the default answer or each other propose rival approaches, so they do not converge on one idea.
  3. **Parallel Hypothesis Racing / Sharded Mining** — Competing architectural bets run in `workspace: "share"` worktrees scored on one frozen baseline, or bug classes / invariant boundaries shard in parallel.

## Use

Trigger naturally with an ambitious quantifiable goal—or name `$delusional-prompts` explicitly—in English or Traditional Chinese:

```text
Our invoice export endpoint takes 12s at p95. Redesign the bottleneck from first principles to make it 100x faster—profile the real entrypoint first, keep outputs identical, and show before/after numbers or the physical floor.
```

```text
We have tuned this sync design three times and it is still fragile. Think differently: which assumptions are we stuck in, and what would the design look like without them? Don't write code yet.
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
- **Climb once, then stop honestly**: After 2 low-yield bets, re-fork once from the assumption they shared. Stop after 2 broken harness runs or 2 more low-yield bets, and report measured architectural, physical, or irreducible-complexity floors honestly.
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
├── reframing.md
├── oracle-design.md
└── examples.md
evals/
├── README.md
└── cases.yaml
scripts/
└── check_skill.py
```

The root `SKILL.md` is a lean universal kernel (`<= 180` lines). Techniques for finding and breaking assumptions live in [references/reframing.md](references/reframing.md), oracle design patterns across problem archetypes live in [references/oracle-design.md](references/oracle-design.md), and before/after calibration instantiations live in [references/examples.md](references/examples.md), all loaded on demand.

## Validate

Run the dependency-free validator:

```bash
python3 scripts/check_skill.py
```

`check_skill.py` enforces the lean `SKILL.md` line cap (`<= 180`), `description` length (`<= 900`), `agents/openai.yaml` metadata (`short_description <= 64`), valid `references/` links (`reframing.md`, `oracle-design.md`, and `examples.md`), and non-empty `evals/cases.yaml`.

The GitHub Actions workflow runs Skills CLI discovery plus project-scoped and global Codex installation smoke tests verifying `references/reframing.md`, `references/oracle-design.md`, and `references/examples.md`. The global test asserts the current `$HOME/.agents/skills` location and rejects the legacy `$HOME/.codex/skills` path.

## Contributing

Contributions should strengthen the universal 6-stage engine, tighten oracle and anti-gaming discipline, or sharpen trigger boundaries and eval coverage without bloating the `SKILL.md` kernel. Behavioral or routing changes should include corresponding positive and negative evaluation cases.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Inspiration

Inspired by Lauren Tan (`@poteto`)'s viral post on *"delusional prompts"*—demonstrating that pairing audacious, seemingly unreasonable engineering targets with tight verification loops breaks agents out of conservative local minima.

## License

MIT © 2026 Rufus Hsu
