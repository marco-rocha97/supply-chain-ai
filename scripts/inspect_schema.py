"""Print the raw schema of every CSV under a directory.

Phase 0 tool. Its job is to put the facts of a dataset in front of you — row
count, columns, dtypes, null share, cardinality — so you can state each table's
grain yourself. It deliberately does not state the grain, and it will not guess
one: "read a dataset's schema and state what each table's grain is" is the
Module 0 criterion in CURRICULUM.md, and a tool that answers it for you turns a
gate into a formality.

Trade-offs, so they are on the record:

- Reads each file in full rather than sampling. Null share and cardinality from a
  sample are wrong in exactly the way that matters (rare nulls, near-unique keys).
  The cost is memory; --nrows is the escape hatch for a file that will not fit.
- pandas dtype inference, not a declared schema. It is inference: an all-digit
  ID column arrives as int64 and a column with one stray null arrives as float64.
  Treat the dtype as a question, not an answer.
- "Candidate key" below means n_unique == n_rows on this file. That is evidence,
  not proof — a key can be unique in one extract and not in the next.
- Wide files (M5 sales, one column per day) are elided in the middle rather than
  printed in full. The elision is itself information: a table with 1,900 columns
  named on a pattern is in wide format, and that shape is a decision someone made
  about the data, not a detail.

Usage:
    python scripts/inspect_schema.py data/olist
    python scripts/inspect_schema.py data/m5 --nrows 100000
    python scripts/inspect_schema.py data/m5 --max-cols 0   # no elision
"""

import argparse
from pathlib import Path

import pandas as pd


def _shown(columns: list[str], max_cols: int) -> tuple[list[str], int]:
    """Head and tail of a wide column list, plus how many were elided."""
    if max_cols <= 0 or len(columns) <= max_cols:
        return list(columns), 0
    head, tail = max_cols - 5, 5
    return list(columns[:head]) + list(columns[-tail:]), len(columns) - max_cols


def inspect(path: Path, nrows: int | None, max_cols: int) -> None:
    df = pd.read_csv(path, nrows=nrows, low_memory=False)
    n = len(df)
    shown, elided = _shown(list(df.columns), max_cols)

    print(f"\n{'=' * 78}\n{path.name}")
    print(f"{n:,} rows x {len(df.columns)} columns"
          + (f"  (first {nrows:,} rows only)" if nrows else ""))
    print(f"{'-' * 78}")
    print(f"{'column':<34} {'dtype':<10} {'null%':>7} {'n_unique':>10}  sample")

    for i, col in enumerate(shown):
        if elided and i == len(shown) - 5:
            print(f"{'...':<34} {'':<10} {'':>7} {'':>10}  {elided:,} columns elided")
        s = df[col]
        nulls = s.isna().mean() * 100
        uniq = s.nunique(dropna=True)
        sample = s.dropna().iloc[0] if s.notna().any() else ""
        sample = str(sample)[:22]
        print(f"{col[:33]:<34} {str(s.dtype):<10} {nulls:>6.1f}% {uniq:>10,}  {sample}")

    keys = [c for c in df.columns if df[c].nunique(dropna=True) == n and n > 0]
    print(f"{'-' * 78}")
    print(f"candidate keys (unique in this file): {', '.join(keys) or 'none'}")
    print("grain: <- you write this, in docs/learning/00-foundations.md")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path, help="directory containing .csv files")
    p.add_argument("--nrows", type=int, default=None,
                   help="read only the first N rows (null share becomes unreliable)")
    p.add_argument("--max-cols", type=int, default=40,
                   help="elide the middle of wide files; 0 prints every column")
    args = p.parse_args()

    files = sorted(args.directory.rglob("*.csv"))
    if not files:
        raise SystemExit(f"no .csv found under {args.directory}")

    for f in files:
        inspect(f, args.nrows, args.max_cols)


if __name__ == "__main__":
    main()
