"""Point d'entrée Streamlit : configuration, barre latérale, routage.
    streamlit run app.py
"""
from __future__ import annotations

import streamlit as st

from co2_atlas import config
from co2_atlas.layout import footer, inject_css, render_sidebar


BUILDERS: dict[str, tuple[str, str, bool]] = {
    "overview": ("app_pages/overview.py", ":material/home:", True),
    "map": ("app_pages/map.py", ":material/public:", False),
    "emitters": ("app_pages/emitters.py", ":material/factory:", False),
    "per_capita": ("app_pages/per_capita.py", ":material/person:", False),
    "mix": ("app_pages/mix.py", ":material/pie_chart:", False),
    "climate": ("app_pages/climate.py", ":material/thermostat:", False),
    "country": ("app_pages/country.py", ":material/compare_arrows:", False),
}


def main() -> None:
    """Orchestre l'application : thème, navigation, page active, pied de page."""
    st.set_page_config(
        page_title="Atlas CO2",
        page_icon=str(config.LOGO_PATH) if config.LOGO_PATH.exists() else None,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_css()
    nav, lang = render_sidebar(BUILDERS)
    nav.run()
    footer(lang)


if __name__ == "__main__":
    main()
