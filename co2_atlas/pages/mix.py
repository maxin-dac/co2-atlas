"""Mix énergétique : décomposition par combustible d'un pays."""
from __future__ import annotations

import streamlit as st

from co2_atlas import data, figures
from co2_atlas.formatting import fmt_country, fmt_num
from co2_atlas.i18n import t
from co2_atlas.layout import CHART_CONFIG, callout, page_header, section

DEFAULT_COUNTRY = "France"


def render(lang: str) -> None:
    """Affiche le mix d'un pays sur la période choisie."""
    years = data.available_years()
    first_year, last_year = years[0], years[-1]
    page_header("mix.eyebrow", "mix.title", "mix.sub", lang)

    options = [data.WORLD] + data.countries()
    labels = [fmt_country(option, lang) for option in options]
    default_index = options.index(DEFAULT_COUNTRY)

    left, right = st.columns([3, 2], gap="large")
    with left:
        country_label = st.selectbox(
            t(lang, "mix.country"),
            options=labels,
            index=default_index,
            key="mix_country",
        )
    country = options[labels.index(country_label)]
    with right:
        start, end = st.slider(
            t(lang, "mix.period"),
            min_value=first_year,
            max_value=last_year,
            value=(1850, last_year),
            key="mix_period",
        )
    show_luc = st.toggle(
        t(lang, "mix.show_luc"), value=False, key="mix_show_luc"
    )

    mix = data.country_mix(country, start, end)
    if mix.empty:
        st.info(t(lang, "common.empty"))
        return

    section(t(lang, "mix.fig_title", country=fmt_country(country, lang)))
    st.plotly_chart(
        figures.fig_mix(mix, lang, show_luc),
        width="stretch",
        config=CHART_CONFIG,
    )

    gap = data.mix_gap_pct(country)
    if gap is not None:
        callout(
            "note",
            t(lang, "mix.identity_title"),
            t(lang, "mix.identity_ok", gap=fmt_num(gap, lang, 2)),
        )
    callout("warn", t(lang, "common.caveat"), t(lang, "mix.note_kuwait"))
    callout("warn", t(lang, "common.caveat"), t(lang, "mix.note_nulls"))
