# Curriculum

The learning spine that runs alongside `ROADMAP.md`. One module per project.

**Governing principle:** learning is *extracted* from the build, not *added* to it.
There are no separate study hours. Every concept below is one you must hold in
order to make a decision the project already requires. If a concept is not needed
to ship, it is not in this curriculum.

**Assessment:** the LinkedIn post is the exam. Explaining a method to a
non-technical supply chain audience, in business terms, is a real comprehension
test — you cannot fake it with borrowed vocabulary.

**Enforcement:** see `.claude/skills/learning-loop/SKILL.md`.

Source keys (`FPP3`, `SPT`, `CM`, …) are defined in `SOURCES.md`.

---

## Module 0 — Foundations · Phase 0 (28 Jul – 10 Aug 2026)

| Concept | You understand it when you can… |
|---|---|
| SCOR vocabulary (plan / source / make / deliver / return) | frame any project below as a SCOR process, and use the words a director already uses |
| Demand vs. sales | explain why sales data is *censored* demand and what that does to a forecast trained on it |
| Data dictionary literacy | read a dataset's schema and state what each table's grain is before writing any code |
| Reproducibility | explain why `data/` is gitignored and what `data/README.md` must contain |

**Sources:** `CM` ch.1–3 · `ASCM-SCOR` · `FPP3` ch.1
**Artifact:** `docs/learning/00-foundations.md`

---

## Module 1 — Forecasting · P1 (11–31 Aug 2026)

The single densest module. Do not rush it; everything downstream consumes its output.

| Concept | You understand it when you can… |
|---|---|
| Baseline discipline | explain why naive/seasonal-naive must be beaten before any model is "good" |
| MAPE pathologies | explain why MAPE is undefined at zero demand and why it systematically rewards under-forecasting |
| WAPE / value-weighted error | explain why weighting by value changes which SKUs your model is allowed to be wrong about |
| MASE | explain what MASE is scaled *by*, and why that makes it comparable across series |
| Bias vs. accuracy | show two forecasts with identical MAPE where one bankrupts you |
| Rolling-origin cross-validation | explain why a random train/test split leaks the future |
| Intermittent demand | explain why Croston's method exists, and why SBA corrects its bias |
| Forecastability | look at a series and argue *before* modelling whether it can be forecast at all |

**Sources:** `FPP3` ch.3, 5 · `HK2006` (mandatory) · `KOLASSA2020` · `SYNBOY2005` · `M5-RESULTS`
**Artifact:** `docs/learning/01-forecasting.md`

---

## Module 2 — Segmentation, policy, and the web stack · P2 (Sep–mid Oct 2026)

Two tracks in parallel. The web track starts from zero and is the largest single
unknown in the whole program — budget accordingly.

### Supply chain track

| Concept | You understand it when you can… |
|---|---|
| Pareto / ABC by value | explain why classifying by unit volume instead of value is a common and expensive mistake |
| XYZ by coefficient of variation | explain what CV measures and why it, not volume, decides policy |
| Differentiated service levels | argue why a uniform 95% service level across all SKUs is always wrong |
| Holding cost | decompose it into capital, storage, obsolescence, and insurance — and defend your number |

**Sources:** `SPT` ch.3, 8 · `CM` ch.11–12

### Web track — from zero

Learn in this order. Each step is a prerequisite for the next.

| Step | Concept | Enough is… |
|---|---|---|
| 1 | HTML / CSS / JS fundamentals | you can build a static page with a file input and a chart, no framework |
| 2 | TypeScript basics | you can type a function's input and output and read a type error |
| 3 | React mental model | you can explain state, props, and re-render — nothing more |
| 4 | Next.js App Router | you can explain what renders at build time vs. in the browser, and why it matters here |
| 5 | Deploy on Vercel | you have a public URL, and you can explain what a "build" produced |
| 6 | DuckDB-WASM | you can run SQL against a local CSV entirely in the browser |
| 7 | Web Workers | you can explain why compute on the main thread freezes the tab |
| 8 | Print stylesheets | your page prints as a defensible one-page report |

**Sources:** `MDN` · `EJS` · `REACTDEV` · `TSHB` · `NEXTLEARN` · `DUCKDB-WASM` · `VERCEL`
**Artifacts:** `docs/learning/02-segmentation.md`, `docs/learning/02-web-stack.md`

> The web track is where a "learn by shipping" program most easily degrades into
> copy-paste. See the AI-assistance rule in the learning-loop skill — it exists
> specifically for this module.

---

## Module 3 — Fulfillment and lateness · P3 (late Oct – early Nov 2026)

| Concept | You understand it when you can… |
|---|---|
| OTIF definition traps | state *whose* promise, measured at *which* event, and against *which* date — and show how each choice moves the number |
| Perfect order | list its components and explain why it is multiplicative, not additive |
| Root-cause decomposition | attribute lateness to seller / lane / region without confusing correlation with cause |
| Classification metrics | explain why accuracy is useless on imbalanced lateness data, and what to use instead |
| Calibration | explain the difference between "ranks well" and "the probability is true" |

**Sources:** `CM` ch.13 · `ASCM-SCOR` (metrics) · `SKLEARN` (model evaluation)
**Artifact:** `docs/learning/03-fulfillment.md`

---

## Module 4 — Freight economics · P4 (Nov 2026)

| Concept | You understand it when you can… |
|---|---|
| Freight rate structure | explain how a carrier actually prices: distance, weight break, zone, accessorials |
| Dimensional weight | explain why a light bulky load costs more than its scale weight |
| Consolidation | explain why cost per kg falls with load density and shipment size |
| Cost-to-serve | attribute cost down to customer and order, not just to lane |
| Interpretation vs. prediction | explain why the model that predicts freight cost best may tell you nothing about what *drives* it |
| Confounding | name a variable that would make "distance drives cost" a false conclusion |

**Sources:** `CM` ch.14 · `SIMCHI` · `SKLEARN` (linear models, inspection)
**Artifact:** `docs/learning/04-freight.md`

---

## Module 5 — Inventory under uncertainty · P5 (Nov–Dec 2026)

| Concept | You understand it when you can… |
|---|---|
| Cycle service level vs. fill rate | explain the difference precisely — they are routinely confused, including in vendor software |
| The safety stock formula | state every assumption behind `z · σ · √L`, and name a real case where each one fails |
| Lead time variability | show why ignoring lead time variance understates safety stock, often badly |
| Non-normal demand | explain what breaks when demand is intermittent or heavily skewed |
| Monte Carlo simulation | defend a simulated policy result against a closed-form one |
| Service level vs. capital curve | put a currency figure on one point of OTIF |

**Sources:** `SPT` ch.6–7 (core) · `ZIPKIN` · `SNYDER` ch.4–5 · `GW2000` (multi-echelon)
**Artifact:** `docs/learning/05-inventory.md`

---

## Module 6 — Promotions · P6 (Dec 2026)

| Concept | You understand it when you can… |
|---|---|
| Baseline estimation | explain why measuring uplift requires a counterfactual, not last month |
| Cannibalization | show volume moving between SKUs rather than being created |
| Halo and forward-buying | explain why a promotion can look profitable in-week and destroy the quarter |
| Difference-in-differences | state the parallel trends assumption and how to check it |
| Correlation vs. causation | explain why observational promotion data cannot, by itself, prove uplift |

**Sources:** `CM` ch.9 · `PETROPOULOS2022` (§ causal) · `SKLEARN`
**Artifact:** `docs/learning/06-promotions.md`

---

## Module 7 — Routing · P7 (Dec 2026 – Jan 2027)

| Concept | You understand it when you can… |
|---|---|
| CVRP formulation | write the objective and constraints before touching a solver |
| Why VRP is hard | explain NP-hardness in terms a director understands, and why "optimal" is usually not the goal |
| Time windows | explain how they interact with capacity and why they can make a problem infeasible |
| Metaheuristics | explain what OR-Tools' local search is doing and why a time limit is a real parameter |
| Benchmark validation | solve a CVRPLIB instance with a published optimum and state your gap |
| Road distance vs. straight line | quantify the error Euclidean distance introduces on real Brazilian geography |

**Sources:** `TV2014` · `ORTOOLS` · `CVRPLIB` · `OSRM`
**Artifact:** `docs/learning/07-routing.md`

> The benchmark step is non-negotiable. A routing result with no known-optimum
> comparison is unverifiable, and publishing one damages credibility.

---

## Module 8 — Network design · P8 (Jan 2027)

| Concept | You understand it when you can… |
|---|---|
| Facility location formulations | distinguish p-median, set covering, and fixed-charge, and pick the right one |
| MILP mechanics | explain what the solver is doing and what an optimality gap means |
| Capex vs. opex trade-off | frame the DC decision in the terms a CFO uses |
| Service coverage | explain the tension between cost and lead time geographically |
| Sensitivity analysis | show which input, if wrong, would change the recommendation |

**Sources:** `DASKIN` · `SNYDER` ch.8 · `ORTOOLS` (MIP) · `INFORMS-JAA` (applied cases)
**Artifact:** `docs/learning/08-network.md`

---

## Capstone — Integration · Feb 2027

| Concept | You understand it when you can… |
|---|---|
| KPI trees | trace a service level target down to the decisions that move it |
| Error propagation | explain how forecast error compounds through inventory into routing |
| Control tower | explain what makes it a decision system rather than a dashboard |
| Bullwhip effect | explain its causes and identify which of your chain's links amplify it |

**Sources:** `CM` ch.10, 17 · `SIMCHI` · `LEE1997`
**Artifact:** `docs/learning/09-capstone.md`

---

## Review cadence

- **Every 3 modules**, reread the earliest notes. Correct what you got wrong.
  Being wrong in an old note and fixing it publicly is stronger content than
  being right the first time.
- **Month 3 (Oct 2026)** — checkpoint. If you cannot explain Module 1 from memory,
  the pace is too fast. Cut scope from the roadmap, not from the curriculum.
