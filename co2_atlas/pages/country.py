"""Analyse pays : fiche du premier pays sélectionné,
comparaison multi-pays et climat local CRU."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from co2_atlas import data, figures
from co2_atlas.formatting import fmt_country, fmt_num, fmt_pct, fmt_year
from co2_atlas.i18n import t
from co2_atlas.layout import CHART_CONFIG, callout, download_button, kpi_row, page_header, section

DEFAULT_COUNTRIES = ["France", "Italy", "United States", "China"]
MAX_COUNTRIES = 8


def render(lang: str) -> None:
    """Affiche la fiche pays et la comparaison multi-pays."""
    latest = data.latest_year()
    page_header("country.eyebrow", "country.title", "country.sub", lang, year=latest)

    country_labels = {fmt_country(c, lang): c for c in data.countries()}
    selected_labels = st.multiselect(
        t(lang, "country.select"),
        options=list(country_labels),
        default=[fmt_country(c, lang) for c in DEFAULT_COUNTRIES],
        max_selections=MAX_COUNTRIES,
        key="country_selection",
    )
    if not selected_labels:
        st.info(t(lang, "common.empty"))
        return
    selected = [country_labels[label] for label in selected_labels]

    first = selected[0]
    first_label = fmt_country(first, lang)
    snap = data.year_snapshot(latest, min_population=None)
    row = snap[snap["country"] == first]
    total = float(row["co2"].iloc[0]) if len(row) else None
    percap = float(row["co2_per_capita"].iloc[0]) if len(row) else None
    rank_volume = data.rank_volume(latest, first)
    rank_pc = data.rank_per_capita(latest, first)
    share = data.country_share(latest, first)
    peak_value = data.peak_value(first)
    peak = data.peak_year(first)

    kpi_row(
        [
            {
                "label": t(lang, "country.kpi_total", year=latest),
                "value": fmt_num(total, lang, 0),
                "unit": t(lang, "common.mt"),
                "sub": first_label,
            },
            {
                "label": t(lang, "country.kpi_percap"),
                "value": fmt_num(percap, lang, 2),
                "unit": t(lang, "common.t"),
                "sub": first_label,
            },
            {
                "label": t(lang, "country.kpi_share", year=latest),
                "value": fmt_num(share, lang, 1),
                "unit": "%",
                "sub": t(lang, "country.kpi_share_sub"),
            },
            {
                "label": t(lang, "country.kpi_rank"),
                "value": "—" if rank_volume is None else str(rank_volume),
                "sub": first_label,
            },
            {
                "label": t(lang, "country.kpi_rank_pc"),
                "value": "—" if rank_pc is None else str(rank_pc),
                "sub": first_label,
            },
            {
                "label": t(lang, "country.kpi_peak_value"),
                "value": "—" if peak_value is None else fmt_num(peak_value, lang, 0),
                "unit": t(lang, "common.mt"),
                "sub": t(lang, "country.kpi_peak_value_sub"),
            },
            {
                "label": t(lang, "country.kpi_peak"),
                "value": "—" if peak is None else fmt_year(peak),
                "sub": first_label,
            },
        ],
        lang,
    )

    section(t(lang, "country.fig_traj"))
    series = {c: data.country_series(c) for c in selected}
    st.plotly_chart(
        figures.fig_country_trajectories(series, lang),
        width="stretch",
        config=CHART_CONFIG,
    )

    rows = []
    for country in selected:
        row = snap[snap["country"] == country]
        total = float(row["co2"].iloc[0]) if len(row) else None
        percap = float(row["co2_per_capita"].iloc[0]) if len(row) else None
        share = data.country_share(latest, country)
        peak_mt = data.peak_value(country)
        rows.append(
            {
                t(lang, "country.col_country"): fmt_country(country, lang),
                t(lang, "country.col_total", year=latest): fmt_num(total, lang, 0),
                t(lang, "country.col_percap"): fmt_num(percap, lang, 2),
                t(lang, "country.col_share"): "—" if share is None else fmt_pct(share, lang, 1),
                t(lang, "country.col_rank"): data.rank_volume(latest, country) or "—",
                t(lang, "country.col_rank_pc"): data.rank_per_capita(latest, country) or "—",
                t(lang, "country.col_peak_mt"): "—" if peak_mt is None else fmt_num(peak_mt, lang, 0),
                t(lang, "country.col_peak"): fmt_year(data.peak_year(country)),
            }
        )
    table = pd.DataFrame(rows)
    st.dataframe(table, width="stretch", hide_index=True)

    raw = pd.DataFrame(
        {
            "country": selected,
            f"co2_{latest}_mt": [
                float(snap.loc[snap["country"] == c, "co2"].iloc[0])
                if len(snap[snap["country"] == c])
                else None
                for c in selected
            ],
            "co2_per_capita_t": [
                float(snap.loc[snap["country"] == c, "co2_per_capita"].iloc[0])
                if len(snap[snap["country"] == c])
                else None
                for c in selected
            ],
            "world_share_pct": [data.country_share(latest, c) for c in selected],
            "peak_mt": [data.peak_value(c) for c in selected],
            "peak_year": [data.peak_year(c) for c in selected],
        }
    )
    download_button(raw, f"country_comparison_{latest}.csv", lang, key="dl_country")

    temperature = {
        c: data.country_temperature(c) for c in selected
    }
    temperature = {c: df for c, df in temperature.items() if not df.empty}
    if temperature:
        section(t(lang, "country.fig_temp"))
        st.plotly_chart(
            figures.fig_country_temperature(temperature, lang),
            width="stretch",
            config=CHART_CONFIG,
        )
        callout("warn", t(lang, "common.caveat"), t(lang, "country.note_cru"))

    callout("note", t(lang, "common.read"), t(lang, "country.note_ranks", year=latest))
