# Sources

Annotated bibliography for `CURRICULUM.md`. Keys are referenced from there.

**On verification.** These were compiled from model knowledge with a May 2026
cutoff. Titles, authors, and editions are high-confidence; **URLs drift and
paywalls change**. The `Check` column flags what to confirm before relying on it.
Verify a source once, then delete its flag — that column should empty out over
the program.

**On priority.** `★` = read before the module starts. Everything else is
reference: consult when the build raises the question, not front-to-back.

---

## Supply chain — core texts

| Key | Work | Use | Check |
|---|---|---|---|
| `CM` ★ | Chopra & Meindl, *Supply Chain Management: Strategy, Planning, and Operation* | The standard graduate text. Closest single thing to the "MBA" framing. Strongest on network design, inventory, and the business framing you need for posts. | current edition |
| `SPT` ★ | Silver, Pyke & Thomas, *Inventory and Production Management in Supply Chains*, 4th ed. | The deep inventory reference. Chapters 6–7 are the real source for Module 5. | — |
| `SNYDER` | Snyder & Shen, *Fundamentals of Supply Chain Theory*, 2nd ed. | Rigorous but readable middle ground between Chopra and Zipkin. Good on facility location. | — |
| `ZIPKIN` | Zipkin, *Foundations of Inventory Management* | Mathematical depth. Consult when `SPT` asserts something without proof. | — |
| `SIMCHI` | Simchi-Levi, Kaminsky & Simchi-Levi, *Designing and Managing the Supply Chain* | Network and distribution strategy; strong on bullwhip. | current edition |
| `NAHMIAS` | Nahmias & Olsen, *Production and Operations Analysis* | Operations fundamentals. Optional if you already have the field experience. | — |

## Forecasting

| Key | Work | Use | Check |
|---|---|---|---|
| `FPP3` ★ | Hyndman & Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed. — **free at otexts.com/fpp3** | The single highest-value source in this list. Rigorous, free, complete. Written in R; use `statsforecast` for the Python equivalents. | — |
| `HK2006` ★ | Hyndman & Koehler (2006), "Another look at measures of forecast accuracy", *Int. J. Forecasting* 22(4) | **Mandatory before P1.** The paper on why MAPE misleads; introduces MASE. P1's entire premise comes from here. | open access? |
| `KOLASSA2020` ★ | Kolassa, "Why the 'best' point forecast depends on the error or accuracy measure", *Int. J. Forecasting* | Shows the metric *determines* the winning forecast. Directly the P1 argument. | exact year/vol |
| `SYNBOY2005` | Syntetos & Boylan (2005), "The accuracy of intermittent demand estimates", *Int. J. Forecasting* | The SBA correction to Croston's known bias. Needed for slow-moving SKUs. | — |
| `PETROPOULOS2022` | Petropoulos et al. (2022), "Forecasting: theory and practice", *Int. J. Forecasting* | Encyclopedic open-access review, ~100 authors. Best single map of the field; use as an index, not a read-through. | arXiv preprint link |
| `M5-RESULTS` | Makridakis, Spiliotis & Assimakopoulos, the M5 competition papers, *Int. J. Forecasting* 2022 | Background/organization and results papers. Directly relevant — M5 is your P1/P5/P6 dataset. Read what actually won and why. | exact titles |
| `M5-KAGGLE` | M5 winning solution write-ups on Kaggle | Practitioner counterpart to the papers. Instructive on feature engineering and validation design. | — |

## Routing and network

| Key | Work | Use | Check |
|---|---|---|---|
| `TV2014` ★ | Toth & Vigo (eds.), *Vehicle Routing: Problems, Methods, and Applications*, 2nd ed., SIAM | The canonical VRP reference. Read the formulation chapters before P7. | — |
| `DASKIN` ★ | Daskin, *Network and Discrete Location*, 2nd ed. | Canonical facility location. Module 8's primary source. | — |
| `CVRPLIB` | CVRPLIB — benchmark CVRP instances with published optima | Non-negotiable for P7 validation. Solve a known instance, report your gap. | **URL — moved between hosts; search "CVRPLIB"** |
| `ORTOOLS` | Google OR-Tools documentation, `developers.google.com/optimization` | Routing and MIP guides. Good tutorials, thin on theory — pair with `TV2014`. | — |
| `OSRM` | OSRM project documentation | Road-network distance/duration matrices. Self-host or use a public instance — check rate limits before building on one. | usage policy |

## Practitioner and industry

| Key | Source | Use | Check |
|---|---|---|---|
| `ASCM-SCOR` ★ | ASCM SCOR model and metric definitions | Canonical definitions of OTIF, perfect order, cash-to-cash. Use these definitions in posts — it signals you know the standard. | current version; access terms |
| `INFORMS-JAA` | *INFORMS Journal on Applied Analytics* (formerly *Interfaces*) | Applied OR case studies with business framing. The closest published analogue to what you are building. Excellent post material. | access |
| `FORESIGHT` | *Foresight: The International Journal of Applied Forecasting* (IIF) | Practitioner-level forecasting. Readable, directly usable in content. | subscription |
| `MSOM` | *Manufacturing & Service Operations Management* (INFORMS) | Academic frontier. Cite sparingly; mostly beyond project scope. | access |
| `LEE1997` | Lee, Padmanabhan & Whang (1997), "The Bullwhip Effect in Supply Chains", *Sloan Management Review* | Foundational and short. Read before the capstone. | — |
| `GW2000` | Graves & Willems, guaranteed-service multi-echelon inventory | The practical multi-echelon framework. Consult for P5's stretch goal. | exact citation |
| `CS1960` | Clark & Scarf (1960), "Optimal policies for a multi-echelon inventory problem", *Management Science* | Historical foundation of multi-echelon. Context, not method. | — |

## Data and ML

| Key | Source | Use | Check |
|---|---|---|---|
| `SKLEARN` ★ | scikit-learn User Guide (not the API reference) | Genuinely educational on model evaluation, linear models, and inspection. Read the narrative sections. | — |
| `NIXTLA` ★ | Nixtla `statsforecast` / `mlforecast` documentation | Python implementations of the classical methods in `FPP3`, including Croston and SBA. Your P1 workhorse. | — |
| `DUCKDB` | DuckDB documentation | SQL engine for both notebooks and browser. Learning its SQL pays off twice. | — |

## Web stack — from zero

| Key | Source | Use | Check |
|---|---|---|---|
| `MDN` ★ | MDN Web Docs | The reference for HTML, CSS, JS, Web Workers, File API. Authoritative; prefer it over blog posts. | — |
| `EJS` | *Eloquent JavaScript* — free online | Free book, real depth. Use if the MDN JS guide moves too fast. | — |
| `TSHB` | TypeScript Handbook | Read only the first sections. You need types on function boundaries, not generics. | — |
| `REACTDEV` ★ | react.dev "Learn" | Official, well-written. Stop after state and effects — you do not need the rest yet. | — |
| `NEXTLEARN` ★ | Next.js official Learn course, `nextjs.org/learn` | Free guided project. The fastest path from zero to a deployed app. Start Module 2's web track here. | — |
| `DUCKDB-WASM` ★ | `duckdb/duckdb-wasm` docs and examples | Read the bundle-selection section carefully — it is where the single-thread vs. `SharedArrayBuffer` decision lives. | — |
| `VERCEL` | Vercel documentation | Deployment, headers, limits. Confirm current function and bandwidth limits yourself; they change. | **limits — verify** |
| `TAILWIND` / `SHADCN` | Tailwind CSS and shadcn/ui docs | Styling. Reference only; do not study. | — |

## Datasets

| Key | Source | Check |
|---|---|---|
| `OLIST` | Kaggle — Brazilian E-Commerce Public Dataset by Olist | **license, schema, date range** — flagged in `ROADMAP.md` as a Phase 0 blocker |
| `M5` | Kaggle — M5 Forecasting (Accuracy / Uncertainty) | **license and competition rules on derivative use** |

---

## How to use this list

1. Read only the `★` items for the current module. Nothing else, ever, in advance.
2. When the build raises a question, come here first — before searching the open web.
   A textbook answer you can cite beats a blog post you cannot defend.
3. When you cite a source in a post or README, cite it precisely: author, year,
   and where the claim appears. Vague authority is worse than none.
4. Anything you cannot verify, mark as unverified in the artifact itself. The
   `Limitations` section exists for exactly this.
