# Changelog

All notable changes to this project will be documented in this file.

## [0.1.0] - 2026-11-30

### Added

- Initial `delusional-prompts` Agent Skill with `SKILL.md` at the repository root for immediate Skills CLI discovery.
- Four verified high-leverage engineering modes: `100x` (order-of-magnitude speedup), `half` (safe 50% codebase reduction), `bug-props` (git-history bug-to-property-test conversion), and `invariants` (implicit invariant discovery, formal proofs, and counterexample hunting).
- Non-negotiable guardrails for verification-first harnesses, branch/worktree isolation, anti-gaming discipline, and honest ceiling reporting.
- Per-mode execution playbook (`references/modes-playbook.md`) and good-vs-bad calibration examples (`references/examples.md`).
- Behavioral evaluation suite (`evals/README.md`, `evals/cases.yaml`), dependency-free validator (`scripts/check_skill.py`), and GitHub Actions validation workflow.
- Bilingual documentation (`README.md`, `README.zh-TW.md`) covering Orca, Codex, Claude Code, and Antigravity (`agy`) installation.
