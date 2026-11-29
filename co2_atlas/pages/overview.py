"""Accueil : bannière, indicateurs clés et historique mondial des émissions."""
from __future__ import annotations

import streamlit as st

from co2_atlas import data, figures
from co2_atlas.formatting import fmt_num, fmt_signed
from co2_atlas.i18n import t
from co2_atlas.layout import CHART_CONFIG, callout, hero, kpi_row, section


def render(lang: str) -> None:
    """Affiche la page d'accueil."""
    latest = data.latest_year()
    temp_latest = data.latest_temperature_year()
    hero(
        "overview.eyebrow",
        "overview.title",
        "overview.sub",
        lang,
        chips=[
            f"Global Carbon Budget {data.gcb_edition()}",
            t(lang, "app.chip_countries", n=len(data.countries())),
            f"1750 – {latest}",
        ],
        year=latest,
    )

    world = data.world_series()
    total = data.world_total(latest)
    percap = world.loc[world["year"] == latest, "co2_per_capita"]
    percap = float(percap.iloc[0]) if len(percap) else None
    anomaly = data.anomaly(temp_latest)
    cumulative_gt = data.world_cumulative() / 1000.0

    kpi_row(
        [
            {
                "label": t(lang, "overview.kpi_total", year=latest),
                "value": fmt_num(total, lang, 0),
                "unit": t(lang, "common.mt"),
                "sub": t(lang, "overview.kpi_total_sub"),
            },
            {
                "label": t(lang, "overview.kpi_percap", year=latest),
                "value": fmt_num(percap, lang, 2),
                "unit": t(lang, "common.t"),
                "sub": t(lang, "overview.kpi_percap_sub"),
            },
            {
                "label": t(lang, "overview.kpi_anomaly", year=temp_latest),
                "value": fmt_signed(anomaly, lang, 2),
                "unit": t(lang, "common.celsius"),
                "sub": t(lang, "overview.kpi_anomaly_sub"),
            },
            {
                "label": t(lang, "overview.kpi_cumul"),
                "value": fmt_num(cumulative_gt, lang, 0),
                "unit": "Gt",
                "sub": t(lang, "overview.kpi_cumul_sub"),
            },
        ],
        lang,
    )

    section(t(lang, "overview.fig_history"))
    st.plotly_chart(
        figures.fig_world_history(world, lang),
        width="stretch",
        config=CHART_CONFIG,
    )

    section(t(lang, "overview.fig_fuels"))
    st.plotly_chart(
        figures.fig_world_fuels(world, lang),
        width="stretch",
        config=CHART_CONFIG,
    )

    callout("note", t(lang, "common.read"), t(lang, "overview.note_read"))
    callout("source", t(lang, "common.source"), t(lang, "overview.note_scope"))
