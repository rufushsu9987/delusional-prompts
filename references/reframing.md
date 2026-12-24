# Reframing: Finding the Assumption to Break

How to run Stages 2 and 3 when the obvious answer keeps winning. This is a search procedure, not a checklist: use what exposes something and skip the rest.

## 1. Hunt Hidden Assumptions

The strongest assumptions are the ones nobody wrote down. Look for them in five places:

| Where it hides | Question that exposes it |
|---|---|
| **The nouns** in the request | "Speed up the *export job*": must there be a job? Restate the request without its nouns. |
| **Existence** | If this were deleted tonight, who would complain, and about what exactly? |
| **Time** | Must this happen now, in this order, once per request? What is already known earlier? What could wait? |
| **Place & ownership** | Why does this component do it, rather than the caller, database, compiler, or build? |
| **Precision & completeness** | Who uses every row, every digit, or this much freshness? |

Then label each with evidence:

- `LAW`: cite the limit (round-trip time, information content, complexity bound, protocol rule). "The library does not support it" is not a law.
- `CONTRACT`: name the dependent (a caller at `file:line`, a customer, a regulation). If you cannot name one, keep looking or ask.
- `HABIT`: say where you looked for a law or dependent and found none.

**Mislabelling is the main failure here.** Calling a `HABIT` a `CONTRACT` keeps you trapped; calling a `CONTRACT` a `HABIT` breaks production. When unsure, treat it as a `CONTRACT` for editing and a `HABIT` for thinking.

## 2. Operators for Forking Worlds

Pick the operator that attacks a specific `HABIT`. Do not run all of them.

| Operator | Move | Example |
|---|---|---|
| **Delete** | Remove the need, not the cost | Stop generating a report that no one opens |
| **Invert** | Swap push/pull, read/write, caller/callee, allow/deny | Maintain the total on write instead of summing on read |
| **Shift time** | Move work to build, write, idle, or never | Compile the schema at build time |
| **Change representation** | Pick a form in which the problem is trivial | Make an illegal state a type that cannot be constructed |
| **Dissolve the boundary** | Merge what is split, or split what is merged | One query that joins, instead of two services that chat |
| **Go to the extreme** | Set a parameter to 0, 1, or infinity and see what design survives | "Zero retries allowed" forces idempotency |
| **Sabotage** | Design the worst possible version, then find where the current system already does that | "To make it flaky, share one clock and one DB" |
| **Import** | Strip the domain words, then ask which field solved this shape long ago | Concurrent edits are version control; retries are accounting ledgers |

For **Import**, transfer the *mechanism*, not the metaphor: state which part maps to which, and where the analogy breaks.

## 3. Check That the Worlds Really Differ

Ideas generated in one sitting tend to be the same idea in different clothes. Before probing:

1. **Same `Breaks:` line?** Merge them.
2. **Same bottleneck left standing?** They share a hidden assumption. Name it and fork a world that breaks it.
3. **Would a reviewer call all of them "sensible"?** You are still inside the frame. Take the assumption you feel least comfortable breaking and build that world honestly.

If you cannot reach three, do not pad with weak variants. Return to the assumption list, because it is incomplete. If it still yields fewer, say so and proceed with what you have.

## 4. Kill Probes

A good probe is cheap, uses real data, and **could actually fail**. State the kill threshold before running it.

- "Most requests repeat" -> count distinct keys in yesterday's log; kill below 60%.
- "Nobody reads this field" -> grep callers and check access logs; one real reader kills it.
- "The work fits in one query" -> run it by hand on production-scale data; kill above 200 ms.

If a probe needs production access or approval you lack, mark the world `Unprobed`, name who can run the probe, and never report it as confirmed.

## 5. Fake Breakthroughs

| Looks bold | Why it is not | Instead |
|---|---|---|
| "Rewrite it in Rust / microservices / AI" | Changes the material and keeps every assumption | Name the assumption the rewrite breaks; if none, drop it |
| Adding a cache or queue in front | Hides the cost, adds invalidation and ordering | Ask why the work repeats at all |
| Picking `100x` because it sounds ambitious | Not connected to any limit | Derive the target from the floor |
| Three options where two are strawmen | The Control won before the fork | Argue each world as its best advocate would |
| Choosing the strangest idea | Novelty is not evidence | Let probes decide; the Control may win |

## 6. Worked Example (Illustrative)

**Request**: *"The dashboard takes 8 s to load. Make it much faster."*

```text
Control:      Add indexes and a 5-minute Redis cache.
Real job:     A manager learns whether anything needs action this morning.
Assumptions:  Totals are computed when the page opens -> HABIT (no caller needs it)
              All 14 widgets load together            -> HABIT (one template, no dependency)
              Raw events are the source for totals    -> HABIT (nothing else was ever built)
              Numbers match the billing ledger        -> CONTRACT (finance reconciles monthly)
              One network round trip, ~40 ms          -> LAW
Floor & gap:  ~50 ms vs 8,000 ms = ~160x. The Control (~3x on a cache miss) is timid.
```

| World | Breaks | Must be true | Cheapest kill | Result |
|---|---|---|---|---|
| A. Maintain totals on write | Computed on open | Few write paths exist | Grep for event inserts; kill above 5 | 2 paths: **survives** |
| B. Send an alert, drop the page | All widgets are needed | Managers only check for exceptions | Access logs; kill if widgets are explored | 40% drill down: **killed** |
| C. Precomputed nightly file | Raw events are the source | Day-old data is acceptable | Ask the owner | Same-day required: **killed** |

World A wins, and killing B still taught something: 60% of visits never go past the first widget, so that widget should render first. The ledger `CONTRACT` becomes part of the oracle: incremental totals must equal a full recount under concurrent, duplicate, and backfilled writes.

**Climbing**: Suppose A stalls at 2 s and two rounds of tuning barely help. Both rounds assumed *the server renders all widgets before responding*. That shared assumption, not the SQL, is the next frame to break.
