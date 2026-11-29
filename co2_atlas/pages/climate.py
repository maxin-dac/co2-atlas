"""Climat : anomalies mondiales et température absolue estimée."""
from __future__ import annotations

import streamlit as st

from co2_atlas import config, data, figures
from co2_atlas.formatting import fmt_num, fmt_signed
from co2_atlas.i18n import t
from co2_atlas.layout import CHART_CONFIG, callout, kpi_row, page_header, section

BASE_YEAR = 1900


def render(lang: str) -> None:
    """Affiche les séries climatiques mondiales."""
    latest = data.latest_temperature_year()
    page_header("climate.eyebrow", "climate.title", "climate.sub", lang)

    anomalies = data.world_anomalies()
    absolute = data.world_absolute_noaa()

    rebased = anomalies[config.HADCRUT5_REBASED]
    anomaly_now = float(rebased.loc[latest])
    anomaly_base = float(rebased.loc[BASE_YEAR])
    # Dernière ligne du NOAA (robuste si la série absolue devait s'arrêter
    # avant la série d'anomalies).
    absolute_now = float(absolute["temp_c"].iloc[-1])

    kpi_row(
        [
            {
                "label": t(lang, "climate.kpi_anomaly", year=latest),
                "value": fmt_signed(anomaly_now, lang, 2),
                "unit": t(lang, "common.celsius"),
                "sub": t(lang, "climate.kpi_anomaly_sub"),
            },
            {
                "label": t(lang, "climate.kpi_absolute", year=latest),
                "value": fmt_num(absolute_now, lang, 2),
                "unit": t(lang, "common.celsius"),
                "sub": t(lang, "climate.kpi_absolute_sub"),
            },
            {
                "label": t(lang, "climate.kpi_since_1900"),
                "value": fmt_signed(anomaly_now - anomaly_base, lang, 2),
                "unit": t(lang, "common.celsius"),
                "sub": t(lang, "climate.kpi_since_sub", year=latest),
            },
        ],
        lang,
    )

    section(t(lang, "climate.fig_anomalies", year=latest))
    st.plotly_chart(
        figures.fig_anomalies(anomalies, lang),
        width="stretch",
        config=CHART_CONFIG,
    )
    callout("warn", t(lang, "common.caveat"), t(lang, "climate.note_baseline"))

    section(t(lang, "climate.fig_absolute"))
    st.plotly_chart(
        figures.fig_absolute(absolute, lang),
        width="stretch",
        config=CHART_CONFIG,
    )
    callout("note", t(lang, "common.read"), t(lang, "climate.note_absolute"))
