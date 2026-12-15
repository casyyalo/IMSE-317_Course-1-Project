# Shared paths, settings and helper functions used by every notebook.
from pathlib import Path

import pandas as pd
import seaborn as sns

# ---------- File locations ----------
ROOT = Path(__file__).resolve().parents[1]   # the project folder
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"
FIG = ROOT / "figures"
RAW_FILE = RAW / "winequality-white.csv"     # white Vinho Verde only (project scope)
CLEAN_FILE = CLEAN / "wine_clean.csv"

# ---------- Analysis settings (change here, every notebook follows) ----------
ALPHA = 0.05              # significance level for every test
DROP_DUPLICATES = True    # cleaning decision (01_cleaning)
PREMIUM_CUTOFF = 7        # quality >= 7 is "premium"
DRY_SUGAR_LIMIT = 4.0     # g/L, EU label limit for "dry"

# ---------- Plot colours ----------
BLUE = "#257de0"
ORANGE = "#f47230"
AQUA = "#00b894"
YELLOW = "#f2a600"
INK = "#191919"     # main text
INK2 = "#666666"    # secondary text
GRID = "#e6e6e6"    # grid lines


def set_style():
    # Apply one consistent look to every chart
    settings = {
        "axes.edgecolor": GRID,
        "grid.color": GRID,
        "axes.labelcolor": INK,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "text.color": INK,
        "axes.titleweight": "bold",
        "axes.titlesize": 12,
        "figure.dpi": 110,
        "savefig.dpi": 150,
        "savefig.bbox": "tight",
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
    sns.set_theme(style="whitegrid", rc=settings)


def save(fig, name):
    # Save a chart as figures/<name>.png
    FIG.mkdir(exist_ok=True)
    path = FIG / f"{name}.png"
    fig.savefig(path)
    return path


def snake(col):
    # Turn a column name like "fixed acidity" into "fixed_acidity" (pH stays as is)
    col = col.strip()
    if col == "pH":
        return col
    return col.lower().replace(" ", "_")


def load_raw():
    # Read the raw semicolon-separated file and give the columns snake_case names
    raw = pd.read_csv(RAW_FILE, sep=";")
    new_names = []
    for col in raw.columns:
        new_names.append(snake(col))
    raw.columns = new_names
    return raw
