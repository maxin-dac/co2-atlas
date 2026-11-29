
import streamlit as st

from co2_atlas.i18n import DEFAULT_LANG
from co2_atlas.pages.per_capita import render

render(st.session_state.get("lang", DEFAULT_LANG))
