# delusional-prompts

> **Your prompts should feel a little delusional.**

`delusional-prompts` is an Agent Skill for ambitious, order-of-magnitude engineering passes backed by strict, automated verification loops.

Conservative prompts ask an agent for modest patches and get conservative local-minima edits back. Asking for something outrageous—making a system 100x faster, deleting half the codebase without breaking anything, turning every historical bug into a property test, or formally proving implicit invariants—forces the agent to question assumptions and rethink architecture, abstractions, and proof boundaries:

> **Outrageous goals without verification produce reckless rewrites. Outrageous goals *with* a fast, objective verification harness break local minima.**

[繁體中文說明](README.zh-TW.md)

## Why

Ordinary optimization or cleanup prompts encourage narrow tweaks around existing abstractions. When the target is deliberately high-leverage, micro-tweaks obviously cannot reach it—so the agent must profile, prune structural bloat, generalize bug classes, or construct proofs while a verification loop keeps every step honest.

| | Conservative Incremental Prompting | `delusional-prompts` |
|---|---|---|
| Primary goal | Safe, localized tweaks | Order-of-magnitude structural breakthroughs |
| Verification timing | Ad-hoc or after editing | Automated verification harness built *before* editing |
| Scope of change | Patch inside existing layers | Rethink complexity, data flow, and boundaries |
| Quality bar | Passes existing smoke checks | Equivalence oracle, property tests, or formal proof |
| Metric discipline | Vulnerable to shortcuts and scope drift | Anti-gaming guardrails—no weakened tests or code-golfing |
| Ceiling behavior | Stops quietly at modest gains | Honest bottleneck analysis and highest verified result |

## How it works

```mermaid
flowchart LR
    A["Ambitious Goal"] --> B["Verification Harness First"]
    B --> C["Explore / Rewrite"]
    C --> D["Verify"]
    D -->|Fail or more headroom| C
    D -->|Verified or ceiling hit| E["Honest Metrics / Ledger"]
```

Before editing production code, the agent establishes an objective verification loop in an isolated branch or worktree. Every rewrite or deletion is checked continuously against that harness, and the run closes with measured before/after metrics, traceability, or an explicit invariant ledger.

## The 4 Modes

### 1. `100x` — Make This 100x Faster

1. Build a deterministic, repeatable baseline benchmark (fixed inputs/seeds, p50/p95 latency, throughput, allocations).
2. Profile where 90%+ of wall time or memory actually goes before optimizing.
3. Rethink algorithmic complexity, data structures, I/O roundtrips, N+1 queries, serialization, lock contention, batching, caching, and runtime boundaries—not micro-tweaks.
4. Check exact or contract-equivalent outputs against a reference oracle and full test suite on every step.
5. Deliver a verified before/after benchmark table, speedup factor, root bottlenecks removed, or the measured physical/architectural ceiling.

### 2. `half` — Delete Half the Codebase Without Breaking Anything

1. Baseline test/build/typecheck status, file count, non-test LOC by module, and public contracts (APIs, CLI flags, schemas, external callers).
2. Cut structural bloat—dead code, retired feature flags, single-use speculative abstractions, pass-through wrappers, duplicated layers, and hand-rolled utilities replaceable by stdlib or existing dependencies.
3. Never delete tests, weaken assertions, or code-golf readability to inflate LOC reduction.
4. Remove code in cohesive commits/steps while running full tests and typechecks after each step.
5. Deliver before/after LOC, file count, dependency diff, and verified test output.

### 3. `bug-props` — Turn Every Bug We've Ever Fixed Into a Property Test

1. Mine git fix/regression/crash/panic/race commits and linked issues, clustering fixes by underlying failure class (roundtrip parsing, idempotency, state transitions, ordering, boundary inputs, concurrency/retries, auth isolation).
2. Generalize point regression fixes into universal property tests in the repository's native library (`fast-check`, `hypothesis`, `proptest`, `quickcheck`, `rapid`, Go fuzzing/property checks).
3. Validate detection power against buggy behavior where practical, ensuring fast CI runtime and deterministic shrinking.
4. Deliver a traceability table (`Commit / Bug Class -> Property Invariant -> Test File -> Result`).

### 4. `invariants` — Find All Implicit Invariants — Formally Prove or Find Counterexamples

1. Inventory implicit invariants across types, assertions, state machines, database constraints, locks, retry/cache logic, and API boundaries.
2. Apply the strongest feasible check per invariant:
   - **Formal / static proof**: type-level encoding, Z3/SMT, TLA+, Lean, Kani/CBMC, Alloy, or exhaustive bounded model checking.
   - **Counterexample hunting**: stateful property testing, fuzzing, concurrency interleaving, adversarial boundary generators.
3. Assign an explicit verdict to every invariant: **Proven**, **Counterexample found** (with minimal failing trace, root cause, and fix), or **Guarded assumption** (with runtime assertions or property tests).
4. Deliver a complete invariant ledger (`Invariant | Location | Verdict | Evidence / Fix`).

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

Use `--agent antigravity-cli` if targeting `agy` directly (`$HOME/.gemini/config/skills/delusional-prompts`).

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

## Use

Invoke a mode directly in English or Traditional Chinese:

```text
Use $delusional-prompts in 100x mode on the indexing pipeline. Build a deterministic benchmark first, profile the real bottlenecks, keep outputs bit-identical, and report the measured speedup or physical ceiling.
```

```text
Use $delusional-prompts to delete half the codebase without breaking anything. Cut structural bloat in verified commits—keep all public contracts, tests, and readability intact.
```

```text
使用 delusional-prompts 把這個 repo 過去修過的所有 bug 轉成 property test。先從 git 歷史歸納失敗類型，用對應的 property-testing 框架實作，並驗證每個測試都能抓到原本的錯誤。
```

```text
使用 delusional-prompts 找出這個模組的所有隱含不變量（implicit invariants），能形式化證明就給出證明，無法證明就找出反例或加上可驗證的守護斷言。
```

## Non-Negotiable Guardrails

- **Verify first, edit second**: Establish a reproducible benchmark, test oracle, typecheck, or model checker before modifying production code.
- **Isolate bold changes**: Run aggressive rewrites and pruning in a dedicated branch or worktree so every change remains reviewable and revertible.
- **Never game the metric**: Never delete or weaken tests and assertions, skip edge cases, disable type checks, or sacrifice readability via code-golfing to hit a number.
- **Report ceilings honestly**: When 100x speedup or 50% code reduction hits an architectural, I/O, or domain-complexity floor, show the measured bottleneck and the highest verified gain achieved.
- **Respect authorization boundaries**: Stop and ask before unauthorized destructive data deletion, external publication, production deployment, or credentialed side effects.

## Repository structure

```text
SKILL.md
agents/
└── openai.yaml
references/
├── modes-playbook.md
└── examples.md
evals/
├── README.md
└── cases.yaml
scripts/
└── check_skill.py
```

The root `SKILL.md` is the canonical entry point. Detailed per-mode playbooks and calibration examples are loaded from `references/` only when needed.

## Validate

Run the dependency-free validator:

```bash
python3 scripts/check_skill.py
```

The GitHub Actions workflow runs Skills CLI discovery plus project-scoped and global Codex installation smoke tests. The global test asserts the current `$HOME/.agents/skills` location and rejects the legacy `$HOME/.codex/skills` path.

## Contributing

Contributions should sharpen architectural ambition or tighten verification and anti-gaming discipline without weakening safety or honesty. Behavioral changes should include or update an evaluation case.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT © 2026 Rufus Hsu
