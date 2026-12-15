# IMSE 317 Course Project: White Wine Quality (Tier 1)

Full statistical analysis of the UCI Wine Quality (white Vinho Verde) data: cleaning, descriptive statistics, queries, probability and distributions, confidence intervals, hypothesis tests and insights. No predictive model.

| Path | Contents |
|---|---|
| `data/raw/` | original `winequality-white.csv` (the only data file used) |
| `data/clean/` | `wine_clean.csv`, cleaning log, summary tables, CI and test results |
| `notebooks/01_cleaning.ipynb` | cleaning, every decision logged |
| `notebooks/02_descriptive.ipynb` | statistics and plots |
| `notebooks/03_queries.ipynb` | pandas and SQL queries |
| `notebooks/04_hypothesis.ipynb` |  probability and distributions, estimation and CIs, tests, sensitivity check |
| `notebooks/05_insights.ipynb` | insight discovery |
| `figures/` | all charts as PNG |
| `docs/` | `Project_Overview.pdf` / `.docx`: plain-language summary of all findings for non-programmers |
| `src/wine_common.py` | shared paths, settings and plot style |

Run: `pip install -r requirements.txt`, then execute notebooks 01 → 05 in order.

**Scope:** white Vinho Verde only. The red-wine file from the same UCI dataset is intentionally not used; the raw file path is set once as `RAW_FILE` in `src/wine_common.py`.

AI assistance was used for the Python/programming side of this project: writing, simplifying and checking the code in the notebooks and `src/wine_common.py`.
