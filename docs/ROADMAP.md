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

> **Verified 29 Jul 2026.** Both datasets downloaded and their schemas read
> against the assumptions above; the fields each project depends on are present,
> so the backlog stands as scoped. Details and licence terms in
> [`../data/README.md`](../data/README.md).

**3. Projects are chained, not independent.** Each consumes the previous one's
output: forecast → inventory → replenishment → load → route. Effort per project
therefore *falls* over time, and the capstone is mostly assembly.

**4. Skills as tutor, not as reading.** The backlog below names **26 of the 132**
skills, all verified to exist as directories in `awesome-supply-chain/skills/`.

**Install rule — this is the single source of truth, and no other section may
restate it with a different number.** Install into `~/.claude/skills/` only the
skills named by the project *currently in progress*, and uninstall them when the
project closes. That is 1–4 skills at any given time. Never install a module in
advance; never install all 26. Loading skills you are not actively using is
context bloat and contradicts the just-in-time principle the curriculum runs on.

One standing exception: `sales-operations-planning` stays installed from Phase 0
through the capstone, because it frames every project rather than serving one.

---

## Phase 0 — Foundation (28 Jul – 10 Aug 2026)

1. Create this repository with the project template below.
2. ~~Build the graphify knowledge graph over `awesome-supply-chain/`.~~
   **Dropped on 29 Jul 2026 — see "Decisions taken" below.**
3. Install the skills P1 needs, and only those: `demand-forecasting`,
   `ml-supply-chain`, plus the standing `sales-operations-planning`. See design
   decision 4 for the rule.
4. Download and validate both datasets; confirm licensing. **This is the item
   that can invalidate the backlog** — the dataset characteristics in design
   decision 2 are recalled from memory, and P3/P4/P7/P8 depend on Olist having
   the expected fields. Do it first.
   *Closed 29 Jul 2026:* fields verified for both datasets, both licences read and
   recorded under "Decisions taken". The backlog stands as scoped.

## Decisions taken

Recorded in the format the learning loop demands: the choice, the reason, and
what would reverse it.

**29 Jul 2026 — Keep Olist under CC BY-NC-SA 4.0, and comply openly.**
*Choice:* Olist stays the backbone for P3/P4/P7/P8. Compliance is handled by five
standing rules, not by a permission request:
1. The data is never redistributed — `data/` is gitignored, `data/README.md`
   documents the download. This removes most of the share-alike surface.
2. Olist is attributed in every README and every post that uses the data.
3. `src/` is MIT; `results/` (figures, `metrics.json`) is CC BY-NC-SA 4.0. Code
   is an independent work, not adapted material; derived figures are.
4. The Olist-based projects stay free and ungated — no paywall, no email capture,
   no form. A gate is what would move the use from arguable to commercial.
5. The web app's sample-data path (Module 2) ships **synthetic** data with the
   same structure, never Olist rows. Serving Olist from our own domain would be
   redistribution, on the most commercial-looking surface in the program.
*Reason:* no other public dataset carries order + promised vs. actual delivery
date + freight + seller + Brazilian geolocation in one base. Dropping it costs
half the roadmap and the exact angle that matches the author's own experience.
The residual exposure is reputational rather than legal — a repository whose
whole claim is "I state the limitations first" cannot be quietly non-compliant —
and stating the licence openly neutralises it.
*Rejected:* (a) swapping to a permissively licensed dataset — UCI Online Retail
II is CC BY 4.0 but has no geo, freight, seller or promise date, so P3/P4/P7/P8
would cease to exist as scoped; (b) asking Olist for written permission — cheap
to send, but it makes the plan wait on an answer that most likely never comes.
*What would reverse it:* lead mechanics turning out to require a gate on the
Olist projects, or Olist objecting. Either one moves P3/P4 to synthetic data
built to the same schema, keeping the method and losing the real-world numbers.

---

**29 Jul 2026 — Keep M5, under Competition Use / Academic / Non-Commercial Use.**
*Choice:* M5 stays the backbone for P1/P2/P5/P6. The rules were read in full on
29 Jul 2026 and permit the use this repository makes: §7.A allows the data
*"for non-commercial purposes only, including ... for academic research and
education."* The five standing rules adopted for Olist carry over unchanged, plus
one that is specific to M5 and stricter than anything Olist imposes:
**no raw M5 rows are ever committed** — not a processed extract, not a `df.head()`
output stored in a notebook. §7.B bans making the data available to any party that
has not accepted the rules, and anyone cloning this repository is such a party.
Aggregates, metrics and figures are outputs rather than the data, and stay.
*Reason:* the terms are more permissive than the Olist licence in the one place
that matters — education is named explicitly instead of being argued from the CC
NC test — and stricter in another: §7.B allows no redistribution at all, where
CC BY-NC-SA allows it under the same licence. Both point the same way for us,
because the data was never going to be committed.
*Rejected:* (a) stripping every notebook output to be safe — that costs the
charts, which are half the showcase value, to solve a problem that only the row
previews create; (b) treating M5 as unusable on the strength of "competition
data" alone, which would have cost four projects to an assumption. For a few
hours on 29 Jul this entry read "treat M5 as restricted until the rules are
read", because the rules page renders client-side and no scripted fetch reaches
it; nothing was published under that provisional posture, and it is superseded
by the verified text summarised in [`../data/README.md`](../data/README.md).
*Open ambiguity, recorded rather than resolved:* §8.B says code developed on the
Competition Data, if shared publicly, is *"required to share it on Kaggle.com"*
and is deemed licensed under an OSI-approved licence permitting commercial use.
Read literally that reaches a GitHub repository. Read in context it does not:
§8.A anchors the section to the Competition Period, the competition closed
30 Jun 2020, and the clause exists to stop a competitor sharing with some rivals
and not others. `src/` is MIT, which already satisfies the licence half of §8.B.
*What would reverse it:* the sponsor or Kaggle objecting, or the M5 projects
acquiring a paywall or an email gate — either moves P1/P2/P5/P6 to synthetic data
on the same schema, keeping the method and losing the real numbers.

---

**29 Jul 2026 — No knowledge graph over `awesome-supply-chain/`.**
*Choice:* Phase 0 ships without graphify. The corpus stays what it already is —
132 `SKILL.md` files read just-in-time, per design decision 4.
*Reason:* a graph is not on the critical path to P1, and a full build over 434k
words calls the API and is not free. The only graph built so far (28 Jul, rooted
at the repo root) indexed 19 files of our own tooling — 92 nodes, no supply chain
content — and its own report said the corpus fits in one context window.
*Rejected:* extracting only the 26 backlog skills. Cheaper, but still pays for a
retrieval layer over a corpus that is being read module by module anyway.
*What would reverse it:* reaching the capstone with cross-module retrieval that
actually hurts — needing to find which skills touch a concept across four
different modules. If that happens, build it then, rooted at
`awesome-supply-chain/`, over the 26 named skills only.

---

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
