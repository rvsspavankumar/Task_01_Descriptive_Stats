# COMPARISON: Pure Python vs Pandas

## Goal
Both scripts were written to produce the same descriptive-statistics view of the same dataset:

- `pure_python_stats.py`
- `pandas_stats.py`

## What Matches
Both approaches report the same dataset-level structure:

- Total rows: 246,745
- Total columns: 40
- Same column set
- Same missing-value pattern concentrated in:
  - `ad_delivery_stop_time`
  - `bylines`
  - `estimated_audience_size`

Both scripts also provide per-column summaries for numeric and non-numeric fields.

## Core Differences
### `pure_python_stats.py`
- Uses only standard library modules (`csv`, `math`, `collections`, `statistics`).
- Requires manual handling for:
  - missing-value normalization
  - type inference
  - numeric conversion edge cases
  - custom stats logic (mean/median/std dev)
- Benefit: transparent logic and stronger understanding of each computation step.
- Cost: more code and more maintenance effort.

### `pandas_stats.py`
- Uses `pandas` for loading, typing, null handling, and summaries.
- Uses built-in operations like:
  - `df.describe()`
  - `df.isna().sum()`
  - `value_counts()`
  - `nunique()`
- Benefit: faster implementation and easier extension for deeper analysis.
- Cost: less visibility into low-level calculations unless manually audited.

## Validation Outcome
For key metrics inspected in both outputs (row/column counts, missing values, and summary trends), results are consistent across the two implementations.

## Key Takeaway
The pure Python version is best for demonstrating statistical fundamentals and handling decisions explicitly. The pandas version is best for productivity, repeatability, and scaling analysis workflows.
