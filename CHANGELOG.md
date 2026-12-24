# Changelog

All notable changes to this project will be documented in this file.

## [0.3.0] - 2026-12-24

The v0.2 engine asked for a bold reframe but gave no method for finding one, and several of its rules worked against it. This release makes reframing a procedure and keeps the verification discipline.

### Added

- **Frame Card** (Stage 2): quarantines the default answer as a `Control`, restates the real job, labels each assumption `LAW` / `CONTRACT` / `HABIT` with evidence, and derives ambition from the gap to the real floor.
- **Rival worlds** (Stage 3): at least 3 approaches that each break a different assumption, eliminated by cheap probes rather than by taste.
- **Thinking-only exit**: requests for direction or a design decision end after Stage 3 with no code edits.
- `references/reframing.md`: assumption-hunting questions, forking operators, distinctness checks, kill probes, fake-breakthrough traps, and a worked example.
- Triggers for being stuck or wanting a different approach, plus eval cases for the new behavior.

### Changed

- **Scope**: "think wide, edit narrow". `L1` now limits edits, not which assumptions may be questioned.
- **Stop-loss**: 2 low-yield bets now trigger one re-fork from the assumption they shared; 2 more end the run. 2 broken harness runs still stop it.
- **Revert rule**: a bet may regress temporarily only as a valley declared in advance with a checkpoint and step limit.
- **Subjective goals** are translated into measurable targets before any edit.
- **Scorecard** now reports the broken assumption, the killed worlds, and the price of relaxing a limiting contract.

## [0.2.0] - 2026-11-30

### Changed

- **Paradigm shift from 4 hardcoded modes to a Universal 6-Stage High-Ceiling Engineering Engine**: Replaced the fixed 4-mode structure in `SKILL.md` with a lean, domain-agnostic loop (`Scope L1` -> `Delusional Reframe` -> `3-Part Hard Oracle` -> `Single-Bet Loop & Revert` -> `Anti-Gaming Audit` -> `PR Scorecard / Honest Ceiling`) applicable to any quantifiable engineering target.
- **Natural auto-triggering and explicit negative fences**: Rewrote the bilingual (EN + zh-TW) `SKILL.md` `description` to trigger naturally on high-leverage engineering intent without requiring users to invoke `$delusional-prompts` or memorized slogans, while explicitly fencing out small PRs, routine single-bug fixes (`oma-debug`), readability-only refactors (`oma-refactor`), frontend CWV audits (`web-perf`), AppSec scans/threat models (`security-*`), read-only QA (`oma-qa`), and plain delegation (`up-to-you`).
- **Composability & daily-driver restraint**: Added clean separation rules for composing with `up-to-you` (Decision Policy vs Verification Contract) and `/swarm` (Author/Verifier oracle isolation and `workspace: "share"` hypothesis racing at `L2`/`L3`), plus strict "suggest, never hijack" restraint during ordinary coding.
- **Metadata & calibration refresh**: Updated `agents/openai.yaml` with a concise mode-agnostic `short_description` (`<= 64` chars) and universal `default_prompt`, and rewrote `references/examples.md` around universal-engine instantiations (covering classic perf/pruning/bug-props/invariants alongside flaky/slow CI loops, retry/crash idempotency, compile-time illegal states, and custom quantifiable goals such as container image size).
- **Stricter validator (`scripts/check_skill.py`)**: Tightened `SKILL.md` maximum line cap from `500` to `180`, enforced `description <= 900` characters, validated `agents/openai.yaml` fields and `short_description <= 64` characters, and required `references/oracle-design.md` and `references/examples.md`.
- **Expanded evaluation suite & CI smoke tests**: Updated `evals/README.md` and expanded `evals/cases.yaml` with positive natural-language triggers, negative anti-triggers, `L1` scoping & dirty-WIP delta baselines, classic anti-gaming traps, novel off-menu goals, and subjective-goal refusal; updated `.github/workflows/validate.yml` to verify `references/oracle-design.md` and `references/examples.md`.
- **Documentation & install accuracy**: Rewrote `README.md`, `README.zh-TW.md`, and `CONTRIBUTING.md` for v0.2.0, including Lauren Tan (`@poteto`) attribution and verified Antigravity install behavior (`--agent antigravity` installs directly to `$HOME/.gemini/config/skills/delusional-prompts` for both Antigravity and `agy` CLI).

### Added

- `references/oracle-design.md`: Archetype-based guide for building ungameable 3-part verification oracles (performance phase attribution & cold/warm separation, Chesterton's Fence reachability & code-only LOC, regression property & mutation detection checks, native-first invariant proof ladders distinguishing code vs abstract models, deterministic fault-injection & flake-free loop oracles, custom-target oracle gate, and dirty-WIP two-tier verification).
- `L1 -> L2 -> L3` blast-radius ladder (defaulting to `L1`), 5-line Baseline + Hypothesis Card, 2-strike Stop-Loss rule, and PR-ready Scorecard format.

### Removed

- `references/modes-playbook.md`: Superseded by the universal engine in `SKILL.md` and archetype-driven `references/oracle-design.md`.

## [0.1.0] - 2026-11-30

### Added

- Initial `delusional-prompts` Agent Skill with `SKILL.md` at the repository root for immediate Skills CLI discovery.
- Four verified high-leverage engineering modes: `100x` (order-of-magnitude speedup), `half` (safe 50% codebase reduction), `bug-props` (git-history bug-to-property-test conversion), and `invariants` (implicit invariant discovery, formal proofs, and counterexample hunting).
- Non-negotiable guardrails for verification-first harnesses, branch/worktree isolation, anti-gaming discipline, and honest ceiling reporting.
- Per-mode execution playbook (`references/modes-playbook.md`) and good-vs-bad calibration examples (`references/examples.md`).
- Behavioral evaluation suite (`evals/README.md`, `evals/cases.yaml`), dependency-free validator (`scripts/check_skill.py`), and GitHub Actions validation workflow.
- Bilingual documentation (`README.md`, `README.zh-TW.md`) covering Orca, Codex, Claude Code, and Antigravity (`agy`) installation.
