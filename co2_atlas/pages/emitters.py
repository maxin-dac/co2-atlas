"""Top émetteurs : classement par volume total et part du monde."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from co2_atlas import data, figures
from co2_atlas.formatting import fmt_country, fmt_num
from co2_atlas.i18n import t
from co2_atlas.layout import CHART_CONFIG, callout, download_button, page_header, section

TOP_OPTIONS = (5, 10, 15, 20)


def render(lang: str) -> None:
    """Affiche le classement des plus gros émetteurs pour l'année choisie."""
    page_header("emitters.eyebrow", "emitters.title", "emitters.sub", lang)

    years = data.available_years()
    left, right = st.columns([3, 1], gap="large")
    with left:
        year = st.slider(
            t(lang, "common.year"),
            min_value=years[0],
            max_value=years[-1],
            value=years[-1],
            step=1,
            key="emitters_year",
        )
    with right:
        n = st.selectbox(
            t(lang, "common.top_n"),
            options=list(TOP_OPTIONS),
            index=1,
            key="emitters_topn",
        )

    snap = data.top_emitters(year, n)
    if snap.empty:
        st.info(t(lang, "common.empty"))
        return

    section(t(lang, "emitters.fig_title", n=n, year=year))
    st.plotly_chart(
        figures.fig_top_emitters(snap, lang, data.world_total(year)),
        width="stretch",
        config=CHART_CONFIG,
    )

    table = pd.DataFrame(
        {
            t(lang, "emitters.col_rank"): [str(r) for r in snap["rank"]],
            t(lang, "emitters.col_country"): [fmt_country(c, lang) for c in snap["country"]],
            t(lang, "emitters.col_total"): [fmt_num(v, lang, 0) for v in snap["co2"]],
            t(lang, "emitters.col_percap"): [
                fmt_num(v, lang, 2) for v in snap["co2_per_capita"]
            ],
            t(lang, "emitters.col_share"): [fmt_num(v, lang, 1) for v in snap["share"]],
        }
    )
    st.dataframe(table, width="stretch", hide_index=True)

    download_button(
        snap[["rank", "country", "co2", "co2_per_capita", "share"]],
        f"top_emitters_{year}.csv",
        lang,
        key=f"dl_emitters_{year}",
    )

    callout("source", t(lang, "common.source"), t(lang, "emitters.note_agg"))
    callout("warn", t(lang, "common.caveat"), t(lang, "emitters.note_luc"))
