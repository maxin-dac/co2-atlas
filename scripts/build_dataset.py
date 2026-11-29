
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from co2_atlas.config import OWID_CO2_MASTER_URL  # noqa: E402

KEEP_COLUMNS: list[str] = [
    "country", "iso_code", "year", "population",
    "co2", "co2_per_capita",
    "coal_co2", "oil_co2", "gas_co2", "cement_co2",
    "flaring_co2", "other_industry_co2",
    "co2_including_luc", "co2_including_luc_per_capita",
]


def build(source: str | Path) -> pd.DataFrame:
    """Filtre l'export OWID et retourne le jeu allégé."""
    df = pd.read_csv(source, low_memory=False)
    missing = [c for c in KEEP_COLUMNS if c not in df.columns]
    if missing:
        raise SystemExit(f"Colonnes absentes de la source : {missing}")

    iso = df["iso_code"].fillna("").astype(str)
    is_country = iso.str.len() == 3
    keep_mask = (df["country"] == "World") | is_country
    lean = df.loc[keep_mask, KEEP_COLUMNS].copy()

    metric_cols = [c for c in KEEP_COLUMNS if c not in ("country", "iso_code", "year")]
    not_empty = lean[metric_cols].notna().any(axis=1)
    lean = lean.loc[not_empty].sort_values(["country", "year"]).reset_index(drop=True)
    return lean


def control_report(lean: pd.DataFrame) -> None:
    """Affiche les valeurs de contrôle attendues (vintage GCP 2026)."""
    def val(country: str, year: int, col: str) -> float:
        row = lean[(lean["country"] == country) & (lean["year"] == year)]
        return float(row[col].iloc[0]) if len(row) else float("nan")

    print(f"entités distinctes : {lean['country'].nunique()} "
          f"(dont World) | années {int(lean['year'].min())}-{int(lean['year'].max())} | "
          f"{len(lean)} lignes")
    print(f"World co2 2025        = {val('World', 2025, 'co2'):.1f} Mt")
    print(f"World par hab. 2025   = {val('World', 2025, 'co2_per_capita'):.2f} t")
    print(f"France co2 2025       = {val('France', 2025, 'co2'):.1f} Mt "
          f"(par hab. {val('France', 2025, 'co2_per_capita'):.2f} t)")
    print(f"Qatar par hab. 2025   = {val('Qatar', 2025, 'co2_per_capita'):.2f} t")
    print(f"Émirats par hab. 2025 = {val('United Arab Emirates', 2025, 'co2_per_capita'):.2f} t")

    top = (lean[(lean["year"] == 2025) & (lean["country"] != "World")
                & (lean["population"] >= 1_000_000)]
           .sort_values("co2_per_capita", ascending=False).head(3))
    print("Top 3 par habitant (pop >= 1M, 2025) :",
          ", ".join(f"{r.country} ({r.co2_per_capita:.1f} t)"
                    for r in top.itertuples()))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path,
                        help="CSV OWID local (prioritaire sur --url)")
    parser.add_argument("--url", default=OWID_CO2_MASTER_URL,
                        help="URL du CSV OWID (défaut : master GitHub OWID)")
    args = parser.parse_args()

    source: str | Path = args.source if args.source else args.url

    lean = build(source)
    out = REPO / "data" / "co2_owid_lean.csv"
    lean.to_csv(out, index=False)
    print(f"écrit : {out} ({out.stat().st_size / 1e6:.1f} Mo)")
    control_report(lean)


if __name__ == "__main__":
    sys.exit(main())
