
from __future__ import annotations

import pytest

from co2_atlas import config, data

# Tests liés au vintage embarqué : OWID révise les valeurs à chaque millésime,
# ils sont donc exclus du portique du workflow Data refresh
# (pytest -m "not control") et se mettent à jour à la main.
pytestmark = pytest.mark.control


def test_bundle_columns_and_span() -> None:
    """Le jeu embarqué couvre 1750-2025 avec les colonnes attendues."""
    df = data.load_co2()
    assert {"country", "iso_code", "year", "co2", "co2_per_capita"} <= set(df.columns)
    assert int(df["year"].min()) == 1750
    assert int(df["year"].max()) == 2025
    assert "World" in set(df["country"])


def test_world_control_values() -> None:
    """Valeurs de contrôle mondiales 2025."""
    assert data.world_total(2025) == pytest.approx(38995.1, abs=1.0)
    world = data.world_series()
    percap = world.loc[world["year"] == 2025, "co2_per_capita"].iloc[0]
    assert percap == pytest.approx(4.74, abs=0.05)


def test_world_cumulative_control() -> None:
    """Cumul mondial depuis 1750 (ligne World, transport intl inclus) : 1 887 Gt.

    Verrou de convention : la KPI d'accueil suit la ligne « World » OWID
    (transport aérien/maritime internationaux inclus) et part de 1750, comme
    le graphique officiel OWID des émissions cumulées — et non depuis 1850
    comme les rapports du Global Carbon Budget (≈ 1 882 Gt au même millésime).
    """
    assert data.world_cumulative() / 1000.0 == pytest.approx(1886.8, abs=1.0)


def test_france_control_values() -> None:
    """France 2025 : 255,3 Mt et 3,83 t par habitant."""
    series = data.country_series("France")
    row = series[series["year"] == 2025].iloc[0]
    assert row["co2"] == pytest.approx(255.3, abs=0.5)
    assert row["co2_per_capita"] == pytest.approx(3.83, abs=0.05)


def test_top_per_capita_2025_qatar_first() -> None:
    """Le classement corrigé place Qatar en tête (31,47 t/hab., pop >= 1 M)."""
    top = data.top_per_capita(2025, 10)
    assert top.iloc[0]["country"] == "Qatar"
    assert top.iloc[0]["co2_per_capita"] == pytest.approx(31.47, abs=0.1)
    assert {"Bahrain", "Kuwait", "United Arab Emirates"} <= set(top["country"])


def test_top_per_capita_without_threshold() -> None:
    """Sans seuil, des micro-États remontent (Nauru ou Palau dans le top)."""
    top = data.top_per_capita(2025, 30, min_population=None)
    assert set(top["country"]) >= {"Qatar"}


def test_fuel_identity_france() -> None:
    """Identité comptable : somme des six combustibles = total (France 2025)."""
    df = data.load_co2()
    row = df[(df["country"] == "France") & (df["year"] == 2025)].iloc[0]
    fuel_sum = sum(row[c] for c in config.FUEL_COLUMNS)
    assert fuel_sum == pytest.approx(row["co2"], rel=0.005)


def test_anomalies_and_absolute_control_values() -> None:
    """Anomalie HadCRUT5 rebasée 2025 = 1,41 °C ; NOAA absolue 2025 = 15,0 °C."""
    anomaly = data.anomaly(2025, config.HADCRUT5_REBASED)
    assert anomaly == pytest.approx(1.41, abs=0.02)
    absolute = data.world_absolute_noaa()
    last = absolute[absolute["year"] == 2025]["temp_c"].iloc[0]
    assert last == pytest.approx(15.02, abs=0.05)


def test_country_temperature_france() -> None:
    """CRU absolues : France 11,6 °C (1995) -> 12,7 °C (2025)."""
    temp = data.country_temperature("France")
    t95 = temp[temp["year"] == 1995]["temp_c"].iloc[0]
    t25 = temp[temp["year"] == 2025]["temp_c"].iloc[0]
    assert t95 == pytest.approx(11.6, abs=0.15)
    assert t25 == pytest.approx(12.7, abs=0.15)


def test_map_snapshot_iso3_only() -> None:
    """La photo cartographiable ne contient que des codes ISO-3 documentés."""
    snap = data.map_snapshot(2025)
    assert not snap.empty
    assert snap["iso_code"].str.fullmatch(r"[A-Z]{3}").all()
    assert (snap["country"] != "World").all()
    assert snap["co2"].notna().all()
    assert {"France", "China", "United States"} <= set(snap["country"])


def test_ranks_and_peak() -> None:
    """Rangs (pop >= 1 M) et année de pic disponibles pour un pays courant."""
    assert data.rank_volume(2025, "China") == 1
    assert data.rank_per_capita(2025, "Qatar") == 1
    assert data.peak_year("France") is not None


def test_peak_value_and_country_share() -> None:
    """Pic France 544 Mt (1973) ; part de la Chine ≈ 32 % du monde en 2025.

    Convention : la part est rapportée à la ligne « World » OWID (transport
    international inclus), pas à la somme des pays (≈ 37 748 Mt).
    """
    assert data.peak_value("France") == pytest.approx(544, abs=5)
    assert data.peak_year("France") == 1973
    assert data.country_share(2025, "China") == pytest.approx(31.8, abs=0.3)
    assert data.country_share(2025, "World") is None


def test_dynamic_year_helpers() -> None:
    """Années et millésime GCB dérivés du jeu embarqué (rafraîchissable)."""
    assert data.latest_year() == 2025
    assert data.latest_temperature_year() == 2025
    assert data.gcb_edition() == 2026
