"""Par habitant : classement corrigé (tri sur la mesure par habitant,
seuil de population d'un million d'habitants)."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from co2_atlas import config, data, figures
from co2_atlas.formatting import fmt_country, fmt_num
from co2_atlas.i18n import t
from co2_atlas.layout import CHART_CONFIG, callout, download_button, page_header, section

TOP_OPTIONS = (5, 10, 15, 20)


def render(lang: str) -> None:
    """Affiche le classement par habitant pour l'année choisie."""
    page_header("per_capita.eyebrow", "per_capita.title", "per_capita.sub", lang)

    years = data.available_years()
    left, right = st.columns([3, 1], gap="large")
    with left:
        year = st.slider(
            t(lang, "common.year"),
            min_value=years[0],
            max_value=years[-1],
            value=years[-1],
            step=1,
            key="per_capita_year",
        )
    with right:
        n = st.selectbox(
            t(lang, "common.top_n"),
            options=list(TOP_OPTIONS),
            index=1,
            key="per_capita_topn",
        )
    min_population = (
        config.MIN_POPULATION
        if st.toggle(
            t(lang, "per_capita.pop_filter"), value=True, key="per_capita_pop"
        )
        else None
    )

    snap = data.top_per_capita(year, n, min_population=min_population)
    if snap.empty:
        st.info(t(lang, "common.empty"))
        return

    section(t(lang, "per_capita.fig_title", n=n, year=year))
    st.plotly_chart(
        figures.fig_per_capita(snap, lang),
        width="stretch",
        config=CHART_CONFIG,
    )

    table = pd.DataFrame(
        {
            t(lang, "per_capita.col_rank_pc"): [str(r) for r in snap["rank_pc"]],
            t(lang, "per_capita.col_country"): [fmt_country(c, lang) for c in snap["country"]],
            t(lang, "per_capita.col_pc"): [
                fmt_num(v, lang, 2) for v in snap["co2_per_capita"]
            ],
            t(lang, "per_capita.col_rank_total"): [
                "—" if pd.isna(r) else str(int(r)) for r in snap["rank_total"]
            ],
            t(lang, "per_capita.col_total"): [fmt_num(v, lang, 0) for v in snap["co2"]],
        }
    )
    st.dataframe(table, width="stretch", hide_index=True)

    download_button(
        snap[["rank_pc", "country", "co2_per_capita", "rank_total", "co2"]],
        f"top_per_capita_{year}.csv",
        lang,
        key=f"dl_per_capita_{year}",
    )

    callout("note", t(lang, "common.read"), t(lang, "per_capita.note_rule"))
    callout("warn", t(lang, "common.caveat"), t(lang, "per_capita.note_threshold"))
