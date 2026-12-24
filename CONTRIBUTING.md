# Contributing

Thank you for helping make `delusional-prompts` sharper, more versatile, and rigorously verifiable.

## Design principles

Every contribution should preserve the invariants of the universal 6-stage engine:

1. **Universal loop over hardcoded mode bloat**: Keep `SKILL.md` as a lean, domain-agnostic kernel (`<= 180` lines) encoding the universal frame-fork-prove loop rather than adding rigid mode menus. Reframing must stay a *procedure* (labelled assumptions, distinct worlds, kill probes), never an exhortation to "think bigger".
2. **3-Part Hard Oracle before production edits**: Require an objective automated metric/check anchored on the real entrypoint or artifact, an explicit preserved contract, and clear anti-gaming rules *before* touching production code (and narrow or decline purely subjective goals).
3. **Scoped `L1` isolation & delta safety**: Default to one hot path or module (`L1`), preserve pre-existing dirty WIP, isolate aggressive rewrites in a dedicated branch/worktree, and judge checks by baseline delta.
4. **Single-bet iteration with revert, climb & stop-loss**: Test one hypothesis at a time and revert failed bets (only a valley declared in advance may regress temporarily). After 2 low-yield bets, re-fork once from the assumption they shared; stop honestly after 2 broken harness runs or 2 more low-yield bets.
5. **Zero metric gaming & real-world reality checks**: Never weaken or delete tests, relax types (`any`, ignores), code-golf readability, benchmark toy mocks, skip Chesterton's Fence dynamic/external reachability checks, write tautological property tests, or claim code-level proof from prose or unbacked abstract models.
6. **Honest ceilings & sharp trigger fences**: Report physical, architectural, or irreducible-complexity floors honestly, and keep clear negative boundaries so routine work stays with specialized skills.

## Pull requests

- Keep `SKILL.md` focused and strictly **`<= 180` lines**, with `description <= 900` characters and `agents/openai.yaml` `short_description <= 64` characters.
- Place reframing techniques in [references/reframing.md](references/reframing.md).
- Place archetype-specific oracle guidance in [references/oracle-design.md](references/oracle-design.md) and calibration examples in [references/examples.md](references/examples.md).
- Add or update **both positive and negative evaluation cases** in [evals/cases.yaml](evals/cases.yaml) for any change to routing, guardrails, or engine stages.
- Run `python3 scripts/check_skill.py` before opening a pull request.
- Explain which local-minima trap, metric-gaming loophole, trigger collision, or verification gap the change addresses.

## Good contributions

- **Positive & negative trigger evals** in `evals/cases.yaml` testing natural EN/zh-TW auto-triggering (without naming `$delusional-prompts`) alongside negative fences against routine bug fixes, readability refactors, browser CWV audits, and plain delegation.
- **Harder oracle & reality-check recipes** in `references/oracle-design.md` (e.g., phase-attributed cold/warm benchmarks, Chesterton's Fence reachability patterns, mutation/revert detection checks, native-first invariant proof ladders, deterministic fault injection, or flake-free CI loops).
- **Universal-loop calibration examples** in `references/examples.md` demonstrating `Problem -> Timid Trap -> Delusional Reframe -> Locked 3-Part Oracle -> Verified Win vs Gaming Failure`.
- **Anti-gaming & stop-loss regression cases** in `evals/cases.yaml`.

## Out of scope

- Expanding `SKILL.md` with hardcoded per-domain mode recipes that belong in `references/oracle-design.md` or custom quantifiable targets.
- Purely subjective goals lacking an objective, ungameable automated oracle.
- Instructions that weaken tests, disable type checks, fabricate benchmark wins, bypass branch/WIP isolation, or skip user authorization for destructive or external actions.
- Hidden external downloads, telemetry, credential access, or third-party dependencies in `scripts/check_skill.py`.
