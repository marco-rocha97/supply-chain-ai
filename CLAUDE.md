# CLAUDE.md

Guidance for Claude Code when working in this repository.

## What this is

A build-in-public portfolio at the intersection of **supply chain** and
**data/AI**: 8 chained projects plus a capstone, built on two public datasets
(Olist, M5), each producing a running artifact with a quantified business result.

The author has prior CPG and logistics/transportation experience and is learning
the data/AI side. **The learning is a deliverable, not a side effect** — see the
learning-loop rules below, which override normal helpfulness.

**Current state: Phase 0.** No code, no `projects/`, no datasets yet. Only planning
and curriculum documents exist.

## Document map

| File | Role |
|---|---|
| `docs/ROADMAP.md` | What gets built, when, and the definition of done |
| `docs/CURRICULUM.md` | What must be understood, module by module |
| `docs/SOURCES.md` | Annotated bibliography; citation keys live here |
| `docs/learning/_template.md` | Template for concept notes |
| `.claude/skills/learning-loop/SKILL.md` | The gates that enforce the learning |
| `STRATEGY.private.md` | Positioning, ICP, lead mechanics — **gitignored, keep it that way** |

Read `ROADMAP.md` before proposing any change to scope or sequence.

## Hard rules

**Never write the author's learning notes.** Files under `docs/learning/` must be
written by the author, in their own words. You may review, question, point out a
conceptual error, or suggest a source — never draft the content. A generated note
passes the gate without producing understanding, which is the only way this
system fails silently. This overrides the usual instinct to be helpful by writing.

**Never commit data.** `data/`, `*.csv`, `*.parquet`, `*.xlsx`, `*.zip` are
gitignored. Each project's `data/README.md` documents how to obtain the data
instead.

**Never invent a citation.** Cite using the keys in `docs/SOURCES.md`. If a claim
has no source in that list, say so rather than producing a plausible-looking
reference. Sources still carrying a `Check` flag are unverified — say that too.

**Language.** Repository artifacts (READMEs, code, `docs/`) in **English**.
LinkedIn posts and the author's learning notes in **Portuguese**.

**Explain trade-offs unprompted.** When generating non-trivial code or analysis,
state the alternatives, why this one, and its failure conditions. The author must
be able to defend every choice publicly.

## Project structure

Each project under `projects/NN-<slug>/`:

```
README.md       # Problem -> Data -> Method -> Result -> Business impact -> Limitations
notebook.ipynb
src/            # functions reused across projects
results/        # figures + metrics.json
data/README.md  # how to obtain the data
```

`results/metrics.json` is mandatory and carries the business number. Without it,
the project is not done.

Projects are **chained**: each consumes the previous one's output
(forecast → inventory → replenishment → load → route). Prefer reusing `src/` from
earlier projects over writing new code.

## Definition of done

Check all of these before calling a project complete:

1. The four learning-loop gates (see the skill)
2. `notebook.ipynb` runs end to end in a clean environment from `data/README.md`
3. `results/metrics.json` exists with the business number
4. README `Limitations` filled in honestly
5. Sources cited with `SOURCES.md` keys
6. Three posts published

Report what is missing without softening it.

## Web app (from Module 2, ~Sep 2026)

A Next.js app deployed on Vercel, planned but not yet started. Two surfaces:
a static showcase reading each project's `metrics.json`, and a self-serve
diagnostic where compute runs **entirely in the browser** via DuckDB-WASM — the
visitor's data never leaves their machine, which is a deliberate product decision,
not an implementation detail. Preserve it.

Constraints already settled: single-threaded DuckDB-WASM build (avoids
`SharedArrayBuffer` and COOP/COEP headers), compute in a Web Worker, guard by
file size before parsing, mobile gets the sample-data path rather than upload.

Heavy Python (OR-Tools, LightGBM) does not run on Vercel — those projects stay
precomputed.

The author is starting the web stack from zero. Explain frontend concepts rather
than assuming them, and follow the ordered path in `CURRICULUM.md` Module 2.

## graphify

**There is no graph, and building one is out of scope.** Decided 29 Jul 2026 and
recorded under "Decisions taken" in `ROADMAP.md`, with the condition that would
reverse it. Do not assume `graphify-out/graph.json` exists, and do not propose
building it — if the reversal condition in that entry is met, the author raises
it, not the assistant.

The PreToolUse hooks in `.claude/settings.json` self-disable while no graph
exists, so they can stay as they are.

## Notes

- **Skills install rule:** only the skills the *current* project names, 1–4 at a
  time, plus the standing `sales-operations-planning`. The rule lives in
  `ROADMAP.md` design decision 4 — never restate it with a different number.
- `awesome-supply-chain/` is a nested git repo (upstream:
  `kishorkukreja/awesome-supply-chain`). It is gitignored to avoid a broken
  submodule pointer. Reference only — never fork it, never try to cover all 132
  skills.
- Public repository: `github.com/marco-rocha97/supply-chain-ai`. Everything
  committed here is world-readable — check `.gitignore` before adding a path.
