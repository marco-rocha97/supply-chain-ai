# Data

Nothing in this directory is committed except this file. See `.gitignore`.

## Why one shared store instead of one copy per project

Olist feeds P3, P4, P7 and P8; M5 feeds P1, P2, P5 and P6. Four copies of each
download would drift apart the moment one project re-downloads. So the raw files
live here once, and each `projects/NN-*/data/README.md` points at this directory
and records what that project consumed — which files, which columns, which
filtering.

The cost of this choice: a project is no longer self-contained. Someone cloning
the repo to reproduce P3 alone still has to read this file. Accepted, because the
alternative is four copies of a 120 MB dataset that are silently different.

## Layout

```
data/
  olist/    # Kaggle: olistbr/brazilian-ecommerce
  m5/       # Kaggle: m5-forecasting-accuracy (competition)
```

## How to obtain

Requires a Kaggle account and an API token. The `kaggle` CLI pinned here is 2.x,
which authenticates from `~/.kaggle/access_token` and only falls back to the
older `kaggle.json`. Generate it at kaggle.com/settings/api — the page hands you
the exact `echo ... > ~/.kaggle/access_token && chmod 600` command.

```bash
uv sync

uv run kaggle datasets download -d olistbr/brazilian-ecommerce -p data/olist --unzip

# M5 is a competition, not a plain dataset: you must accept the rules on the
# competition page first, or the download returns 403.
uv run kaggle competitions download -c m5-forecasting-accuracy -p data/m5
unzip -d data/m5 data/m5/m5-forecasting-accuracy.zip
```

Then read the schema before writing anything:

```bash
uv run python scripts/inspect_schema.py data/olist
uv run python scripts/inspect_schema.py data/m5
```

## Licensing

- **Olist — CC BY-NC-SA 4.0.** Verified 29 Jul 2026: the Kaggle API reports
  `License(s): CC-BY-NC-SA-4.0` at download time. How the three obligations are
  handled is decided under "Decisions taken" in `ROADMAP.md` — read that entry
  before publishing anything derived from this data.
  - *BY* — attribute Olist in every project README and post that uses it.
  - *NC* — no commercial use. This repository is openly positioned as
    professional evidence, so the line between "portfolio" and "commercial" is a
    judgement call: the Olist projects stay free and ungated, which is what keeps
    them on the right side of it.
  - *SA* — derivatives distributed under the same licence. Applies to processed
    extracts, not to the analysis code.
- **M5 — Kaggle competition data: Competition Use, Academic, Non-Commercial Use.**
  No general open licence. Downloading requires accepting the competition rules
  (rules accepted 29 Jul 2026). Competition sponsor: University of Nicosia;
  competition closed 30 Jun 2020, late submission still open. Rules read in full
  on 29 Jul 2026 from the logged-in rules page — the page renders client-side, so
  no scripted fetch can reach it and no terms file ships in the download. The
  clauses that bear on this repository:
  - **§7.A Data Access and Use** — the data may be used *"for non-commercial
    purposes only, including for participating in the Competition and on
    Kaggle.com forums, and for academic research and education."* Education is
    named explicitly, which is narrower and clearer than the CC NC test that
    governs Olist.
  - **§7.B Data Security** — *"not to transmit, duplicate, publish, redistribute
    or otherwise provide or make available the Competition Data to any party not
    participating in the Competition"*, plus a duty to keep the data from anyone
    who has not accepted the rules. **This is stricter than Olist's CC BY-NC-SA**,
    which permits redistribution under the same licence. M5 permits none.
  - **§8.B Public Code Sharing** — code developed on the Competition Data, if
    shared, is *"required to share it on Kaggle.com"* and is deemed licensed under
    an OSI-approved licence that does not limit commercial use. See the ambiguity
    note under "Decisions taken" in `ROADMAP.md`.
  - **No attribution clause.** The rules impose none. Crediting M5 in every README
    and post is a house rule, not an obligation.

  Operational consequences, on top of the five standing rules in `ROADMAP.md`:
  1. **No raw M5 rows are ever committed** — not a processed extract, not a
     `df.head()` output saved in a notebook. Someone cloning this repository has
     not accepted the rules, so a stored row preview is making the data available
     to them. Aggregates, metrics and figures are outputs, not the data, and are
     fine. Cost accepted: the committed notebook is less readable than one with
     row previews; stripping *all* outputs would cost the charts instead, which
     are half the showcase value.
  2. The web app's sample-data path ships synthetic data, never M5 rows — same
     rule already adopted for Olist, and here it is explicit in §7.B rather than
     inferred.
  3. The M5 projects stay free and ungated. A paywall or email gate is what would
     move the use out of "non-commercial ... education".

## Field verification (Phase 0, item 4)

Checked 29 Jul 2026 against the actual download: the fields the roadmap's design
decision 2 assumed from memory are present. `olist_orders_dataset` carries
`order_estimated_delivery_date` alongside `order_delivered_customer_date`
(3.0% null), so the promise-vs-actual comparison P3 needs exists;
`olist_order_items_dataset` carries `freight_value` and `seller_id` for P4;
`olist_geolocation_dataset` carries lat/lng for P7/P8. **P3/P4/P7/P8 stand as
scoped.**

M5 likewise: `sales_train_evaluation` carries the SKU x store hierarchy
(`item_id`, `dept_id`, `cat_id`, `store_id`, `state_id`) over 1,941 daily
columns; `calendar` carries events and SNAP flags; `sell_prices` carries price by
store, item and week. **P1/P2/P5/P6 stand as scoped.** Note that price is weekly
while sales are daily — that mismatch is a modelling decision waiting in P1, not
a defect.
