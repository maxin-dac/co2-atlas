"""Accès aux données embarquées : CO2 (OWID allégé) et températures.

Fonctions pures sans dépendance Streamlit (testables hors runtime) ;
la lecture des CSV est mémoïsée au niveau du module via ``lru_cache``.
"""
from __future__ import annotations

from functools import lru_cache

import pandas as pd

from co2_atlas import config

WORLD = "World"


# ---------------------------------------------------------------------------
# Chargements (mémoïsés)
# ---------------------------------------------------------------------------
@lru_cache(maxsize=1)
def load_co2() -> pd.DataFrame:
    """Jeu CO2 allégé : 223 pays + total mondial, 1750-2025."""
    df = pd.read_csv(config.CO2_CSV)
    df["year"] = df["year"].astype(int)
    return df


@lru_cache(maxsize=1)
def load_temperature() -> pd.DataFrame:
    """Séries de température OWID : anomalies mondiales et absolues CRU."""
    return pd.read_csv(config.TEMPERATURE_CSV)


# ---------------------------------------------------------------------------
# CO2 : monde et pays
# ---------------------------------------------------------------------------
def available_years() -> list[int]:
    """Années couvertes par la série mondiale."""
    world = load_co2()[load_co2()["country"] == WORLD]
    return sorted(world["year"].astype(int).unique().tolist())


def latest_year() -> int:
    """Dernière année couverte par la série mondiale CO2.

    Dynamique : suit le jeu embarqué, donc les rafraîchissements automatiques
    (workflow Data refresh) sans modification du code.
    """
    return available_years()[-1]


def latest_temperature_year() -> int:
    """Dernière année disponible des anomalies mondiales (HadCRUT5 rebasée)."""
    temp = load_temperature()
    world = temp[(temp["entity"] == WORLD) & (temp["source"] == config.HADCRUT5_REBASED)]
    return int(world["year"].max())


def gcb_edition() -> int:
    """Édition du Global Carbon Budget du jeu embarqué.

    GCB N publie les données jusqu'à l'année N-1 incluse : l'édition se
    déduit donc de la dernière année disponible.
    """
    return latest_year() + 1


def countries() -> list[str]:
    """Liste alphabétique des pays du jeu (agrégat World exclu)."""
    df = load_co2()
    return sorted(df.loc[df["country"] != WORLD, "country"].unique().tolist())


def world_series() -> pd.DataFrame:
    """Série mondiale annuelle : co2, par habitant, six combustibles."""
    df = load_co2()
    cols = ["year", "co2", "co2_per_capita", *config.FUEL_COLUMNS]
    world = df.loc[df["country"] == WORLD, cols].sort_values("year")
    return world.reset_index(drop=True)


def world_total(year: int) -> float | None:
    """Total mondial de CO2 fossile pour une année (Mt)."""
    df = load_co2()
    row = df[(df["country"] == WORLD) & (df["year"] == year)]
    return float(row["co2"].iloc[0]) if len(row) else None


def world_cumulative() -> float:
    """Cumul mondial depuis 1750 (Mt), calculé sur la série embarquée."""
    world = world_series()
    return float(world["co2"].sum())


def year_snapshot(year: int, min_population: int | None = None) -> pd.DataFrame:
    """Photo des pays pour une année : total, par habitant, population."""
    df = load_co2()
    snap = df[(df["country"] != WORLD) & (df["year"] == year)]
    cols = ["country", "co2", "co2_per_capita", "population"]
    snap = snap[cols].dropna(subset=["co2"])
    if min_population is not None:
        snap = snap[snap["population"] >= min_population]
    return snap.reset_index(drop=True)


def map_snapshot(year: int) -> pd.DataFrame:
    """Photo cartographiable d'une année : code ISO-3, pays, mesures.

    Ne retient que les territoires identifiés par un code ISO à trois
    lettres et documentés pour l'année demandée : le reste du monde
    apparaîtra en terre non colorée sur la carte.
    """
    df = load_co2()
    snap = df[(df["country"] != WORLD) & (df["year"] == year)]
    snap = snap[snap["iso_code"].fillna("").str.fullmatch(r"[A-Z]{3}")]
    snap = snap.dropna(subset=["co2"])
    cols = ["iso_code", "country", "co2", "co2_per_capita"]
    return snap[cols].reset_index(drop=True)


def top_emitters(year: int, n: int = 10) -> pd.DataFrame:
    """Classement par volume, avec part du total mondial."""
    snap = year_snapshot(year)
    snap = snap.sort_values("co2", ascending=False).head(n).reset_index(drop=True)
    snap["rank"] = snap.index + 1
    total = world_total(year)
    snap["share"] = snap["co2"] / total * 100.0 if total else float("nan")
    return snap


def top_per_capita(
    year: int, n: int = 10, min_population: int = config.MIN_POPULATION
) -> pd.DataFrame:
    """Classement par habitant (règle du notebook : population minimale),
    avec rang et volume total pour le double classement."""
    snap = year_snapshot(year, min_population=min_population)
    snap = snap.sort_values("co2_per_capita", ascending=False).reset_index(drop=True)
    snap["rank_pc"] = snap.index + 1
    by_volume = snap.sort_values("co2", ascending=False).reset_index(drop=True)
    volume_rank = {c: i + 1 for i, c in enumerate(by_volume["country"])}
    snap["rank_total"] = snap["country"].map(volume_rank)
    return snap.head(n)


def country_series(country: str) -> pd.DataFrame:
    """Serie annuelle d'un pays : co2 et par habitant."""
    df = load_co2()
    row = df[(df["country"] == country)][["year", "co2", "co2_per_capita"]]
    return row.sort_values("year").reset_index(drop=True)


def country_mix(country: str, start: int, end: int) -> pd.DataFrame:
    """Mix d'un pays sur une période : six combustibles + totaux."""
    df = load_co2()
    cols = ["year", "co2", "co2_including_luc", *config.FUEL_COLUMNS]
    row = df[(df["country"] == country) & df["year"].between(start, end)]
    row = row[cols].sort_values("year").reset_index(drop=True)
    for col in config.FUEL_COLUMNS:
        row[col] = row[col].fillna(0.0)
    return row


def mix_gap_pct(country: str) -> float | None:
    """Écart médian (%) entre somme des six combustibles et total CO2."""
    df = load_co2()
    row = df[(df["country"] == country) & df["co2"].notna()]
    if row.empty:
        return None
    fuel_sum = row[config.FUEL_COLUMNS].fillna(0.0).sum(axis=1)
    gap = ((fuel_sum - row["co2"]).abs() / row["co2"] * 100.0).median()
    return float(gap)


def peak_year(country: str) -> int | None:
    """Année du maximum d'émissions annuelles du pays."""
    series = country_series(country)
    series = series.dropna(subset=["co2"])
    if series.empty:
        return None
    return int(series.loc[series["co2"].idxmax(), "year"])


def peak_value(country: str) -> float | None:
    """Valeur du pic d'émissions annuelles du pays (Mt)."""
    series = country_series(country)
    series = series.dropna(subset=["co2"])
    if series.empty:
        return None
    return float(series["co2"].max())


def country_share(year: int, country: str) -> float | None:
    """Part du pays dans les émissions mondiales de l'année (%).

    Dénominateur : la ligne « World » OWID (transport international inclus),
    même convention que ``top_emitters``. Hors périmètre pays → ``None``.
    """
    df = load_co2()
    row = df[
        (df["country"] == country)
        & (df["country"] != WORLD)
        & (df["year"] == year)
    ]
    total = world_total(year)
    if row.empty or row["co2"].isna().iloc[0] or not total:
        return None
    return float(row["co2"].iloc[0]) / float(total) * 100.0


def rank_volume(year: int, country: str) -> int | None:
    """Rang du pays par volume parmi les pays d'au moins 1 M d'habitants."""
    snap = year_snapshot(year, min_population=config.MIN_POPULATION)
    snap = snap.sort_values("co2", ascending=False).reset_index(drop=True)
    idx = snap.index[snap["country"] == country]
    return int(idx[0]) + 1 if len(idx) else None


def rank_per_capita(year: int, country: str) -> int | None:
    """Rang du pays par habitant parmi les pays d'au moins 1 M d'habitants."""
    snap = year_snapshot(year, min_population=config.MIN_POPULATION)
    snap = snap.sort_values("co2_per_capita", ascending=False).reset_index(drop=True)
    idx = snap.index[snap["country"] == country]
    return int(idx[0]) + 1 if len(idx) else None


# ---------------------------------------------------------------------------
# Températures
# ---------------------------------------------------------------------------
def world_anomalies() -> pd.DataFrame:
    """Anomalies mondiales par source, sur un index année."""
    temp = load_temperature()
    world = temp[(temp["entity"] == WORLD) & (temp["value_type"] == "anomaly")]
    pivot = world.pivot_table(index="year", columns="source", values="temp_c")
    bounds = world[world["source"] == config.HADCRUT5_REBASED][
        ["year", "bound_lower", "bound_upper"]
    ].set_index("year")
    out = pivot.join(bounds, how="left")
    return out.sort_index()


def anomaly(year: int, source: str = config.HADCRUT5_REBASED) -> float | None:
    """Anomalie mondiale d'une année pour la source choisie."""
    temp = load_temperature()
    row = temp[
        (temp["entity"] == WORLD)
        & (temp["source"] == source)
        & (temp["year"] == year)
    ]
    return float(row["temp_c"].iloc[0]) if len(row) else None


def world_absolute_noaa() -> pd.DataFrame:
    """Température absolue mondiale estimée : base 13,9 °C + anomalie NOAA."""
    temp = load_temperature()
    noaa = temp[
        (temp["entity"] == WORLD)
        & (temp["source"] == config.NOAA_SOURCE)
    ].sort_values("year")[["year", "temp_c"]]
    noaa = noaa.rename(columns={"temp_c": "anomaly"})
    noaa["temp_c"] = config.NOAA_ABSOLUTE_BASE_C + noaa["anomaly"]
    return noaa.reset_index(drop=True)


def country_temperature(country: str) -> pd.DataFrame:
    """Températures absolues annuelles d'un pays (CRU-CY, terres)."""
    temp = load_temperature()
    row = temp[
        (temp["entity"] == country) & (temp["value_type"] == "absolute")
    ]
    return row[["year", "temp_c"]].sort_values("year").reset_index(drop=True)
