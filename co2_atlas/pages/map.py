"""Carte mondiale : choroplèthe des émissions par pays (volume ou habitant)."""
from __future__ import annotations

import streamlit as st

from co2_atlas import data, figures
from co2_atlas.formatting import fmt_country, fmt_num
from co2_atlas.i18n import t
from co2_atlas.layout import CHART_CONFIG, callout, download_button, kpi_row, page_header, section

FIRST_YEAR = 1850


def render(lang: str) -> None:
    """Affiche la carte choroplèthe des émissions pour l'année choisie."""
    latest = data.latest_year()
    page_header("map.eyebrow", "map.title", "map.sub", lang, year=latest)

    years = [year for year in data.available_years() if year >= FIRST_YEAR]
    metric_labels = {t(lang, "map.metric_volume"): "volume",
                     t(lang, "map.metric_percap"): "percap"}
    left, right = st.columns([3, 2], gap="large")
    with left:
        year = st.slider(
            t(lang, "common.year"),
            min_value=years[0],
            max_value=years[-1],
            value=years[-1],
            step=1,
            key="map_year",
        )
    with right:
        metric_label = st.radio(
            t(lang, "map.metric"),
            options=list(metric_labels),
            horizontal=True,
            key="map_metric",
        )
    metric = metric_labels[metric_label]

    snap = data.map_snapshot(year)
    if snap.empty:
        st.info(t(lang, "common.empty"))
        return

    top_vol = data.top_emitters(year, 1)
    top_pc = data.top_per_capita(year, 1)
    top_vol_row = top_vol.iloc[0] if not top_vol.empty else None
    top_pc_row = top_pc.iloc[0] if not top_pc.empty else None
    kpi_row(
        [
            {
                "label": t(lang, "map.kpi_top_vol", year=year),
                "value": (
                    fmt_country(top_vol_row["country"], lang)
                    if top_vol_row is not None else "—"
                ),
                "sub": (
                    t(lang, "map.kpi_top_vol_sub",
                      value=fmt_num(top_vol_row["co2"], lang, 0))
                    if top_vol_row is not None else ""
                ),
            },
            {
                "label": t(lang, "map.kpi_top_pc", year=year),
                "value": (
                    fmt_country(top_pc_row["country"], lang)
                    if top_pc_row is not None else "—"
                ),
                "sub": (
                    t(lang, "map.kpi_top_pc_sub",
                      value=fmt_num(top_pc_row["co2_per_capita"], lang, 1))
                    if top_pc_row is not None else ""
                ),
            },
            {
                "label": t(lang, "map.kpi_countries"),
                "value": str(len(snap)),
                "sub": t(lang, "map.kpi_countries_sub", year=year),
            },
        ],
        lang,
    )

    fig_key = "map.fig_title_pc" if metric == "percap" else "map.fig_title_vol"
    section(t(lang, fig_key, year=year))
    st.plotly_chart(
        figures.fig_world_map(snap, lang, metric),
        width="stretch",
        config=CHART_CONFIG,
    )

    download_button(
        snap.rename(columns={"iso_code": "iso3", "country": "country",
                             "co2": f"co2_{year}_mt",
                             "co2_per_capita": f"co2_per_capita_{year}_t"}),
        f"world_map_{year}.csv",
        lang,
        key=f"dl_map_{year}",
    )

    callout("note", t(lang, "common.read"), t(lang, "map.note_read"))
    callout("source", t(lang, "common.source"), t(lang, "map.note_scope"))
