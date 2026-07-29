# Roadmap — Supply Chain × Data/AI

A six-month, build-in-public program turning supply chain decision problems into
running, measurable artifacts on public data.

**Status:** Phase 0 — Foundation (28 Jul – 10 Aug 2026)

Companion documents:
[`CURRICULUM.md`](./CURRICULUM.md) — what must be understood, module by module ·
[`SOURCES.md`](./SOURCES.md) — annotated bibliography ·
[`../.claude/skills/learning-loop/SKILL.md`](../.claude/skills/learning-loop/SKILL.md) — the gates that enforce it

---

## Why this exists

`awesome-supply-chain` (vendored locally for reference) is a curated collection:
132 `SKILL.md` files and four curation READMEs. `find -name "*.py"` returns
**zero** — there is no executable code, no data, no tests.

That is the gap this repository fills. The value is not in summarizing the
material again; it is in converting it into artifacts that **run**, on real data,
producing results stated in business language — cost, service level, working
capital.

The same gap exists in the wider conversation: consultants who describe without
building, and data scientists who build without business framing. Every artifact
here is meant to be evidence of both.

**Target after ~6 months:** 8 chained projects plus a capstone.

---

## Design decisions

**1. A new repository, not a fork.** `awesome-supply-chain` stays a local
reference only. Forking a curated list produces no evidence of capability.

**2. Two backbone datasets, not eight.** Relearning a data domain for every
project is what breaks cadence on a part-time budget.

| Dataset | Source | Role |
|---|---|---|
| Olist Brazilian E-Commerce | Kaggle `brazilian-ecommerce` | Orders, freight, geolocation, promised vs. actual delivery date, sellers → logistics & transportation |
| M5 / Walmart | Kaggle | SKU × store hierarchy, calendar, price, promotion → CPG & demand |

> Dataset characteristics below are recalled from memory and **must be verified
> in Phase 0** — scope, columns, and license — before the backlog is final. If
> Olist lacks the expected fields, projects P3/P4/P7/P8 change.

**3. Projects are chained, not independent.** Each consumes the previous one's
output: forecast → inventory → replenishment → load → route. Effort per project
therefore *falls* over time, and the capstone is mostly assembly.

**4. Skills as tutor, not as reading.** The backlog below names **26 of the 132**
skills, all verified to exist as directories in `awesome-supply-chain/skills/`.

Install them **per module, not all at once** — the 4–5 skills the current project
needs, into `~/.claude/skills/`. Loading 26 at once is context bloat, and it
contradicts the just-in-time principle the curriculum runs on.

---

## Phase 0 — Foundation (28 Jul – 10 Aug 2026)

1. Create this repository with the project template below.
2. Build the graphify knowledge graph **over `awesome-supply-chain/`, not over
   this repo.** A graph was built on 28 Jul 2026 rooted at the repo root; because
   `awesome-supply-chain/` is gitignored, it indexed only 19 files of our own
   docs and tooling — 92 nodes, none of them supply chain content. Its own report
   says the corpus fits in one context window and does not need a graph.

   The graph that is worth building is over the skills corpus: **434k words**
   across 132 files, versus the 16k words actually indexed. Run it with
   `awesome-supply-chain/` as root and a separate output directory.

   Budget it: the 16k-word build cost ~92k input tokens. The skills corpus is
   roughly 26× larger. Note also that only `graphify update` is AST-only and
   free — a full build calls the API.
3. Install the ~12 backlog skills into `~/.claude/skills/`.
4. Download and validate both datasets; confirm licensing.

## Project template

```
projects/01-forecast-baseline/
  README.md       # Problem -> Data -> Method -> Result -> Business impact -> Limitations
  notebook.ipynb  # exploration
  src/            # functions reused across projects
  results/        # figures + metrics.json
  data/README.md  # how to obtain the data (data is never committed)
```

`results/metrics.json` is mandatory and carries **the business number**. Without
a number, the project is not done.

---

## Backlog — 8 projects in 4 pairs

Each pair shares a dataset: learn the domain once, use it twice.
Three weeks per project, six per pair.

### Pair 1 — Demand (M5) · 11 Aug – 21 Sep 2026

**P1. An honest forecasting baseline.**
Naive / seasonal-naive vs. ETS vs. LightGBM, scored with **value-weighted MAPE**
and bias — not plain MAPE.
*Problem:* "85% accuracy" is a number without meaning.
Skills: `demand-forecasting`, `ml-supply-chain`.

**P2. ABC/XYZ segmentation with differentiated inventory policy.**
Stop treating every SKU alike.
*Problem:* capital tied up in the wrong items while the items that matter stock out.
Skills: `inventory-optimization`, `replenishment-strategy`.

### Pair 2 — Delivery (Olist) · 22 Sep – 2 Nov 2026

**P3. OTIF and delivery-promise diagnostics.**
Predict lateness and decompose the cause (seller, lane, region).
*Problem:* an unrealistic delivery promise destroys NPS and generates service cost.
Skills: `ecommerce-fulfillment` (Olist is e-commerce — closer fit than the generic),
`order-fulfillment`, `track-and-trace`.

**P4. Anatomy of freight cost.**
What actually drives cost per kg: distance, density, region, consolidation.
*Problem:* freight treated as a non-negotiable black box.
Skills: `freight-optimization`.

### Pair 3 — Inventory and promotion (M5) · 3 Nov – 14 Dec 2026

**P5. Safety stock under real uncertainty.**
Variability in both demand **and** lead time; deliver the service level vs.
tied-up capital curve.
*Problem:* what each point of OTIF actually costs.
Skills: `stochastic-inventory-models`, `multi-echelon-inventory`,
`newsvendor-problem`, `economic-order-quantity`.

**P6. Promotions: uplift and cannibalization.**
*Problem:* promotions that lift volume and destroy margin.
Skills: `promotional-planning`, `markdown-optimization`.

### Pair 4 — Network and routing (Olist) · 15 Dec 2026 – 1 Feb 2027

*(extended to absorb the end-of-year break)*

**P7. Routing on a real road network.**
CVRP with time windows via OR-Tools + OSRM on Brazilian road data, benchmarked
against naive region-based routing.
*Problem:* 10–20% of distance wasted.
Skills: `capacitated-vrp` (exact match for this project), `vrp-time-windows`,
`vehicle-routing-problem`, `last-mile-delivery`.

**P8. Distribution network design.**
Facility location: how many DCs, where, and the cost vs. lead time trade-off.
*Problem:* a multi-million capex decision made on intuition.
Skills: `facility-location-problem`, `cpg-network-design` (matches the CPG
vertical), `distribution-center-network`, `network-design`.

### Capstone · Feb 2027

Chain P1 → P5 → P3 → P7 into a simple control tower: forecast feeds inventory,
which feeds replenishment, which feeds load building, which feeds routing. A
dashboard over the chain's KPIs. Roughly 80% will already be built.

Skills: `control-tower-design`, `sales-operations-planning`,
`load-building-optimization`, `demand-supply-matching`.

> `sales-operations-planning` is worth reading early rather than at the capstone:
> S&OP is the language of the target buyer, and it frames every project above.

---

## Definition of done

A project is closed only when:

1. `notebook.ipynb` runs end to end in a clean environment, starting from
   `data/README.md`;
2. `results/metrics.json` exists and contains the business number;
3. the README's **Limitations** section is filled in honestly;
4. the accompanying write-ups are published.

---

## Standing constraints

- **Hard timebox.** VRP and facility location will overrun. Past three weeks,
  ship what exists with explicit limitations. Shipping beats completeness.
- **Public data is not proprietary data.** Every write-up states that the data is
  public. No invented case studies.
- **Olist covers 2016–2018 and M5 is US retail.** These demonstrate method, never
  current-market benchmarks — and the write-up says so before a reader does.
- **Do not fork `awesome-supply-chain`. Do not attempt to cover all 132 skills.**
  Eight deep projects are worth more than 132 summaries.
