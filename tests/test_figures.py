
from __future__ import annotations

import math

import plotly.graph_objects as go
import pytest

from co2_atlas import config, data, figures
from co2_atlas.i18n import LANGS


def _world() -> object:
    return data.world_series()


def test_fig_world_history_and_fuels() -> None:
    for lang in LANGS:
        world = data.world_series()
        history = figures.fig_world_history(world, lang)
        fuels = figures.fig_world_fuels(world, lang)
        assert isinstance(history, go.Figure) and len(history.data) == 1
        assert isinstance(fuels, go.Figure) and len(fuels.data) == len(config.FUEL_COLUMNS)


def test_fig_world_history_marks_historical_dips_in_both_languages() -> None:
    expected = {
        "fr": {
            1932: "Grande Dépression",
            1945: "Fin de la guerre",
            1975: "Récession après le choc pétrolier de 1973",
            1982: "Récession mondiale 1980–82",
            1992: "Transition post-soviétique",
            2009: "Crise financière mondiale",
        },
        "en": {
            1932: "Great Depression",
            1945: "End of WWII",
            1975: "1973 oil crisis recession",
            1982: "1980–82 global recession",
            1992: "Post-Soviet transition",
            2009: "Global financial crisis",
        },
    }

    for lang, expected_marks in expected.items():
        annotations = figures.fig_world_history(data.world_series(), lang).layout.annotations
        texts_by_year = {int(annotation.x): annotation.text for annotation in annotations}
        assert {year: texts_by_year[year] for year in expected_marks} == expected_marks


def test_fig_top_emitters_and_per_capita() -> None:
    for lang in LANGS:
        emitters = figures.fig_top_emitters(
            data.top_emitters(2025, 10), lang, data.world_total(2025)
        )
        per_capita = figures.fig_per_capita(data.top_per_capita(2025, 10), lang)
        assert len(emitters.data[0].y) == 10
        assert per_capita.data[0].y[0] == "Qatar"


def test_fig_world_map_both_metrics() -> None:
    snap = data.map_snapshot(2025)
    for lang in LANGS:
        for metric in ("volume", "percap"):
            fig = figures.fig_world_map(snap, lang, metric)
            assert isinstance(fig, go.Figure)
            assert len(fig.data) == 1
            trace = fig.data[0]
            assert trace.type == "choropleth"
            assert len(trace.locations) == len(snap)
            assert fig.layout.geo.projection.type == "natural earth"


def test_fig_world_map_colorbar_is_sqrt_scale() -> None:
    """Graduations sur valeurs réelles (100 Mt à 10 000 Mt), axe en racine."""
    fig = figures.fig_world_map(data.map_snapshot(2025), "fr", "volume")
    colorbar = fig.data[0].colorbar
    assert colorbar.tickvals == pytest.approx(
        [math.sqrt(100), math.sqrt(1_000), math.sqrt(3_000), math.sqrt(10_000)]
    )
    assert colorbar.ticktext[0] == "100"


def _luminance(hex_color: str) -> float:
    """Luminance perçue (0 = noir, 1 = blanc) d'une couleur #RRGGBB."""
    value = hex_color.lstrip("#")
    r, g, b = (int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def test_fig_world_map_scale_goes_light_to_dark() -> None:
    """Le gradient va du plus clair au plus foncé : l'émetteur maximal
    (Chine) porte la teinte la plus sombre, devant la Russie."""
    scale = [color for _, color in figures._map_colorscale()]
    luminances = [_luminance(color) for color in scale]
    assert luminances == sorted(luminances, reverse=True)

    snap = data.map_snapshot(2025)
    fig = figures.fig_world_map(snap, "fr", "volume")
    trace = fig.data[0]
    z = {loc: value for loc, value in zip(trace.locations, trace.z, strict=False)}
    assert z["CHN"] > z["RUS"]


def test_fig_world_map_small_emitters_stay_light() -> None:
    """Échelle racine : un émetteur modeste reste visuellement loin du
    maximum (France ≈ 2 % du volume de la Chine → moins de 20 % de teinte)."""
    snap = data.map_snapshot(2025)
    fig = figures.fig_world_map(snap, "fr", "volume")
    trace = fig.data[0]
    zmax = max(trace.z)
    z = {loc: value / zmax for loc, value in zip(trace.locations, trace.z, strict=False)}
    assert z["CHN"] == pytest.approx(1.0)
    assert z["FRA"] < 0.20
    assert z["RUS"] < 0.45


def test_fig_mix_with_luc_overlay() -> None:
    mix = data.country_mix("France", 1900, 2025)
    for show_luc in (False, True):
        fig = figures.fig_mix(mix, "fr", show_luc)
        expected = len(config.FUEL_COLUMNS) + (1 if show_luc else 0)
        assert len(fig.data) == expected


def test_fig_anomalies_and_absolute() -> None:
    for lang in LANGS:
        anomalies = figures.fig_anomalies(data.world_anomalies(), lang)
        absolute = figures.fig_absolute(data.world_absolute_noaa(), lang)
        assert len(anomalies.data) >= 5  # bande + trois séries
        assert len(absolute.data) == 1


def test_fig_country_trajectories_and_temperature() -> None:
    series = {"France": data.country_series("France"),
              "Italy": data.country_series("Italy")}
    traj = figures.fig_country_trajectories(series, "en")
    temp = figures.fig_country_temperature(
        {"France": data.country_temperature("France")}, "en"
    )
    assert len(traj.data) == 2
    assert len(temp.data) == 1
