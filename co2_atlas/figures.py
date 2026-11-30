"""Constructeurs de graphiques Plotly — thème « terre / brun » de l'application.

Fonctions pures (aucune dépendance Streamlit) : chaque constructeur reçoit
des données déjà préparées par ``co2_atlas.data`` et la langue d'affichage.
"""
from __future__ import annotations

import math

import pandas as pd
import plotly.graph_objects as go

from co2_atlas import config
from co2_atlas.formatting import fmt_country, fmt_num
from co2_atlas.i18n import t

# Palettes cyclique (séries multiples) et par combustible — teintes terre
# dérivées du brun : caramel, ambre, rouille, sauge, teal sourd...
CYCLE = ["#A9713C", "#4E9A8A", "#E8A33D", "#C25B41", "#7FC7A0",
         "#C9A227", "#A3AEBB", "#8D5A97"]
FUEL_COLORS = {
    "coal_co2": "#7A7268",      # anthracite chaud
    "oil_co2": "#A9713C",       # caramel (poste dominant)
    "gas_co2": "#E8A33D",       # ambre (flamme)
    "cement_co2": "#C2B49A",    # sable
    "flaring_co2": "#C25B41",   # rouille
    "other_industry_co2": "#55483C",  # brun sombre
}
FONTS = config.FONT_UI


# ---------------------------------------------------------------------------
# Socle de style
# ---------------------------------------------------------------------------
def _base_layout(y_title: str | None, lang: str, height: int = 420,
                 legend: bool = False, x_title: str | None = None,
                 margins: dict | None = None) -> go.Layout:
    """Mise en page commune : fond transparent, filets discrets, légende haute.

    ``x_title`` actif pour les barres horizontales (valeurs en abscisse) ;
    ``y_title=None`` pour les axes catégoriels.
    """
    layout = go.Layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": config.TEXT, "size": 12, "family": FONTS},
        margin=margins or {"l": 64, "r": 24, "t": 10 if not legend else 34, "b": 44},
        xaxis={
            "gridcolor": "#1F2730",
            "zerolinecolor": "#1F2730",
            "title": {"text": x_title if x_title is not None else t(lang, "axis.year")},
        },
        yaxis={
            "gridcolor": "#1F2730",
            "zerolinecolor": "#1F2730",
            "title": {"text": y_title, "standoff": 12},
        },
        hoverlabel={
            "bgcolor": config.SURFACE,
            "bordercolor": config.BORDER,
            "font": {"color": config.TEXT, "family": FONTS},
        },
        dragmode=False,
        colorway=CYCLE,
        showlegend=legend,
    )
    if legend:
        layout.legend = {
            "orientation": "h",
            "yanchor": "bottom",
            "y": 1.02,
            "x": 0,
            "font": {"size": 12, "color": config.MUTED},
            "bgcolor": "rgba(0,0,0,0)",
        }
    return layout


def _nice_ticks(vmin: float, vmax: float, target: int = 6) -> list[float]:
    """Graduations « rondes » (1 / 2 / 2,5 / 5 × 10^k) couvrant le domaine."""
    span = vmax - vmin
    if span <= 0:
        return [vmax]
    raw = span / target
    magnitude = 10 ** math.floor(math.log10(raw))
    candidates = [1.0, 2.0, 2.5, 5.0, 10.0]
    norm = raw / magnitude
    step_factor = min(candidates, key=lambda c: abs(c - norm))
    step = magnitude * step_factor
    start = math.ceil(vmin / step) * step
    ticks = []
    value = start
    while value <= vmax + step * 0.001:
        ticks.append(round(value, 10))
        value += step
    return ticks


def _apply_ticks(fig: go.Figure, lang: str, vmin: float, vmax: float,
                  axis: str = "y") -> None:
    """Graduations formatées selon la langue (38 995 / 38,995) sur l'axe voulu."""
    ticks = _nice_ticks(vmin, vmax)
    if not ticks:
        return
    step = ticks[1] - ticks[0] if len(ticks) > 1 else ticks[0]
    decimals = 0 if step >= 1 else (1 if step >= 0.1 else 2)
    fig.update_layout(
        {f"{axis}axis": {
            "tickvals": ticks,
            "ticktext": [fmt_num(v, lang, decimals) for v in ticks],
        }}
    )


def _hover_text(values: pd.Series, lang: str, decimals: int = 1) -> list[str]:
    """Tableau de textes de survol pré-formatés par langue."""
    return [fmt_num(v, lang, decimals) for v in values]


def _rgba(hex_color: str, alpha: float) -> str:
    """Convertit #RRGGBB en rgba(r, g, b, alpha)."""
    value = hex_color.lstrip("#")
    r, g, b = (int(value[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r}, {g}, {b}, {alpha})"


# ---------------------------------------------------------------------------
# Carte choroplèthe
# ---------------------------------------------------------------------------
def _map_colorscale() -> list[list[str]]:
    """Dégradé interpolé de la palette carte (sombre -> accent -> ambre)."""
    steps = config.MAP_SCALE
    n = len(steps) - 1
    return [[i / n, color] for i, color in enumerate(steps)]


def fig_world_map(snap: pd.DataFrame, lang: str, metric: str) -> go.Figure:
    """Choroplèthe mondial : volume total ou par habitant.

    L'intensité de couleur suit une échelle en racine carrée : le dégradé
    progresse moins vite que les émissions, si bien que les petits et moyens
    émetteurs restent visuellement éloignés des très gros (la Chine porte
    seule la teinte maximale) tout en restant discernables entre eux. Les
    territoires absents du jeu apparaissent en terre neutre.
    """
    if metric == "percap":
        values = snap["co2_per_capita"].astype(float)
        legend_key = "map.legend_pc"
        hover_unit = " t"
        tick_values = (1, 3, 10, 30)
    else:
        values = snap["co2"].astype(float)
        legend_key = "map.legend_vol"
        hover_unit = " Mt"
        # Graduations espacées sur l'axe racine (10 Mt collerait à 100 Mt).
        tick_values = (100, 1_000, 3_000, 10_000)

    transformed = values.clip(lower=0).map(math.sqrt)
    zmax = float(transformed.max()) if len(transformed) else 1.0
    hover = [
        f"{fmt_country(name, lang)}<br><b>{fmt_num(v, lang, 1)}{hover_unit}</b>"
        for name, v in zip(snap["country"], values, strict=False)
    ]

    fig = go.Figure(go.Choropleth(
        locations=snap["iso_code"],
        z=transformed,
        locationmode="ISO-3",
        colorscale=_map_colorscale(),
        zmin=0.0,
        zmax=zmax,
        marker={"line": {"color": config.GEO_BORDER, "width": 0.5}},
        hovertext=hover,
        hovertemplate="%{hovertext}<extra></extra>",
        colorbar={
            "title": {"text": t(lang, legend_key),
                      "side": "top", "font": {"size": 11, "color": config.MUTED}},
            "thickness": 10,
            "len": 0.55,
            "x": 1.0,
            "ticks": "outside",
            "tickfont": {"size": 10.5, "color": config.MUTED},
            "tickvals": [math.sqrt(v) for v in tick_values if math.sqrt(v) <= zmax],
            "ticktext": [fmt_num(v, lang, 0) for v in tick_values],
            "outlinecolor": config.BORDER,
            "outlinewidth": 1,
            "bgcolor": "rgba(0,0,0,0)",
        },
    ))

    layout = _base_layout(None, lang, height=540,
                          margins={"l": 8, "r": 8, "t": 16, "b": 8})
    layout.geo = {
        "projection": {"type": "natural earth"},
        "showframe": False,
        "showcoastlines": False,
        "showland": True,
        "landcolor": config.GEO_LAND,
        "showocean": True,
        "oceancolor": "rgba(0,0,0,0)",
        "showlakes": False,
        "showcountries": False,
        "bgcolor": "rgba(0,0,0,0)",
        "resolution": 110,
    }
    fig.update_layout(layout)
    return fig


# ---------------------------------------------------------------------------
# Accueil — historique mondial
# ---------------------------------------------------------------------------
def fig_world_history(world: pd.DataFrame, lang: str) -> go.Figure:
    """Courbe des émissions mondiales avec repères historiques."""
    fig = go.Figure(go.Scatter(
        x=world["year"], y=world["co2"],
        mode="lines",
        line={"color": config.ACCENT, "width": 2.5},
        fill="tozeroy",
        fillcolor=_rgba(config.ACCENT, 0.16),
        text=_hover_text(world["co2"], lang, 0),
        hovertemplate="%{x} · %{text} Mt",
    ))
    fig.update_layout(_base_layout(t(lang, "axis.mt"), lang))

    marks = [
        (1850, "overview.ann_1850", 0, 44),
        (1932, "overview.ann_1932", 0, -48),
        (1945, "overview.ann_1945", -22, 82),
        (1950, "overview.ann_1950", 0, 44),
        (1975, "overview.ann_1975", -20, -56),
        (1982, "overview.ann_1982", 24, 64),
        (1992, "overview.ann_1992", 0, -58),
        (2009, "overview.ann_2009", 0, 54),
        (2020, "overview.ann_2020", 0, -50),
    ]
    for year, key, ax, ay in marks:
        y = world.loc[world["year"] == year, "co2"]
        if len(y):
            fig.add_annotation(
                x=year, y=float(y.iloc[0]),
                text=t(lang, key),
                showarrow=True, arrowhead=0, arrowsize=0.6,
                arrowcolor=config.MUTED, arrowwidth=1,
                font={"size": 11, "color": config.MUTED},
                ax=ax, ay=ay,
            )
    _apply_ticks(fig, lang, 0, float(world["co2"].max()))
    return fig


def fig_world_fuels(world: pd.DataFrame, lang: str) -> go.Figure:
    """Aires empilées : émissions mondiales par combustible."""
    fig = go.Figure()
    for col in config.FUEL_COLUMNS:
        fig.add_trace(go.Scatter(
            x=world["year"], y=world[col],
            name=t(lang, f"fuel.{col[:-4]}"),
            mode="lines",
            stackgroup="fuels",
            line={"width": 0.5, "color": FUEL_COLORS[col]},
            fillcolor=_rgba(FUEL_COLORS[col], 0.75),
            hovertemplate="%{x} · %{y:,.0f} Mt",
        ))
    fig.update_layout(_base_layout(t(lang, "axis.mt"), lang, legend=True))
    _apply_ticks(fig, lang, 0, float(world["co2"].max()))
    return fig


# ---------------------------------------------------------------------------
# Classements — top émetteurs ; par habitant
# ---------------------------------------------------------------------------
def fig_top_emitters(snap: pd.DataFrame, lang: str, world_total: float | None) -> go.Figure:
    """Barres horizontales des plus gros émetteurs, part du monde en étiquette."""
    labels: list[str] = []
    for row in snap.itertuples():
        share = f" · {fmt_num(row.share, lang, 1)}%" if pd.notna(row.share) else ""
        labels.append(fmt_num(row.co2, lang, 0) + " Mt" + share)
    display = [fmt_country(c, lang) for c in snap["country"]]
    fig = go.Figure(go.Bar(
        x=snap["co2"], y=display,
        orientation="h",
        marker={"color": config.ACCENT, "line": {"width": 0}},
        text=labels, textposition="outside",
        textfont={"size": 11, "color": config.MUTED},
        hovertemplate="%{y} · %{x:,.0f} Mt",
    ))
    fig.update_layout(_base_layout(
        None, lang, height=30 * len(snap) + 60,
        x_title=t(lang, "axis.mt"),
        margins={"l": 132, "r": 56, "t": 10, "b": 10},
    ))
    fig.update_layout(yaxis={"autorange": "reversed"})
    _apply_ticks(fig, lang, 0, float(snap["co2"].max()), axis="x")
    return fig


def fig_per_capita(snap: pd.DataFrame, lang: str) -> go.Figure:
    """Barres horizontales du classement par habitant."""
    texts = [fmt_num(v, lang, 1) + " t" for v in snap["co2_per_capita"]]
    display = [fmt_country(c, lang) for c in snap["country"]]
    fig = go.Figure(go.Bar(
        x=snap["co2_per_capita"], y=display,
        orientation="h",
        marker={"color": config.ACCENT, "line": {"width": 0}},
        text=texts, textposition="outside",
        textfont={"size": 11, "color": config.MUTED},
        hovertemplate="%{y} · %{x:,.2f} t",
    ))
    fig.update_layout(_base_layout(
        None, lang, height=30 * len(snap) + 60,
        x_title=t(lang, "axis.t_per_capita"),
        margins={"l": 132, "r": 56, "t": 10, "b": 10},
    ))
    fig.update_layout(yaxis={"autorange": "reversed"})
    _apply_ticks(fig, lang, 0, float(snap["co2_per_capita"].max()), axis="x")
    return fig


# ---------------------------------------------------------------------------
# Mix énergétique
# ---------------------------------------------------------------------------
def fig_mix(mix: pd.DataFrame, lang: str, show_luc: bool) -> go.Figure:
    """Aires empilées du mix d'un pays, trajectoire LUC en option."""
    fig = go.Figure()
    for col in config.FUEL_COLUMNS:
        fig.add_trace(go.Scatter(
            x=mix["year"], y=mix[col],
            name=t(lang, f"fuel.{col[:-4]}"),
            mode="lines", stackgroup="mix",
            line={"width": 0.5, "color": FUEL_COLORS[col]},
            fillcolor=_rgba(FUEL_COLORS[col], 0.75),
            hovertemplate="%{x} · %{y:,.1f} Mt",
        ))
    if show_luc and mix["co2_including_luc"].notna().any():
        fig.add_trace(go.Scatter(
            x=mix["year"], y=mix["co2_including_luc"],
            name=t(lang, "mix.luc_label"),
            mode="lines",
            line={"color": config.TEXT, "width": 1.5, "dash": "dot"},
            hovertemplate="%{x} · %{y:,.1f} Mt",
        ))
    fig.update_layout(_base_layout(t(lang, "axis.mt"), lang, legend=True))
    _apply_ticks(fig, lang, 0, float(mix["co2"].max(skipna=True) or 0))
    return fig


# ---------------------------------------------------------------------------
# Climat
# ---------------------------------------------------------------------------
def fig_anomalies(anom: pd.DataFrame, lang: str) -> go.Figure:
    """Trois séries d'anomalies mondiales + bande d'incertitude HadCRUT5."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=anom.index, y=anom["bound_lower"], name=t(lang, "climate.band_label"),
        mode="lines", line={"width": 0},
        fillcolor=_rgba(config.ACCENT, 0.12),
        fill="none", hoverinfo="skip", showlegend=False,
    ))
    fig.add_trace(go.Scatter(
        x=anom.index, y=anom["bound_upper"],
        mode="lines", line={"width": 0},
        fill="tonexty", fillcolor=_rgba(config.ACCENT, 0.12),
        hoverinfo="skip", showlegend=False,
    ))
    styles = [
        (config.HADCRUT5_REBASED, config.ACCENT, "climate.legend_rebased"),
        (config.HADCRUT5_1990, config.WARM, "climate.legend_1990"),
        (config.NOAA_SOURCE, "#7FC7A0", "climate.legend_noaa"),
    ]
    for source, color, key in styles:
        if source in anom.columns:
            fig.add_trace(go.Scatter(
                x=anom.index, y=anom[source],
                name=t(lang, key),
                mode="lines",
                line={"color": color, "width": 1.8},
                text=[f"{v:+.2f}" for v in anom[source]],
                hovertemplate="%{x} · %{text} °C",
            ))
    fig.update_layout(_base_layout(t(lang, "axis.anomaly"), lang, height=440, legend=True))
    fig.update_layout(yaxis={"zerolinecolor": "#4A5568", "zerolinewidth": 1})
    source_cols = [s for s in (config.HADCRUT5_REBASED, config.HADCRUT5_1990,
                               config.NOAA_SOURCE) if s in anom.columns]
    vmax = max(float(anom[c].max()) for c in source_cols)
    vmin = min(float(anom[c].min()) for c in source_cols)
    _apply_ticks(fig, lang, vmin, vmax)
    return fig


def fig_absolute(abs_df: pd.DataFrame, lang: str) -> go.Figure:
    """Température absolue estimée (NOAA) + référence 1901-2000."""
    fig = go.Figure()
    fig.add_hline(
        y=config.NOAA_ABSOLUTE_BASE_C,
        line={"color": config.MUTED, "width": 1, "dash": "dot"},
        annotation_text=t(lang, "climate.ref_label"),
        annotation_font={"size": 11, "color": config.MUTED},
    )
    fig.add_trace(go.Scatter(
        x=abs_df["year"], y=abs_df["temp_c"],
        mode="lines",
        line={"color": config.ACCENT_LIGHT, "width": 2.2},
        text=[f"{v:.2f}" for v in abs_df["temp_c"]],
        hovertemplate="%{x} · %{text} °C",
    ))
    fig.update_layout(_base_layout(t(lang, "axis.temperature"), lang, height=380))
    _apply_ticks(fig, lang,
                 float(abs_df["temp_c"].min()), float(abs_df["temp_c"].max()))
    return fig


# ---------------------------------------------------------------------------
# Analyse pays
# ---------------------------------------------------------------------------
def fig_country_trajectories(series: dict[str, pd.DataFrame], lang: str) -> go.Figure:
    """Courbes superposées des pays sélectionnés."""
    fig = go.Figure()
    for i, (country, df) in enumerate(series.items()):
        fig.add_trace(go.Scatter(
            x=df["year"], y=df["co2"],
            name=fmt_country(country, lang),
            mode="lines",
            line={"color": CYCLE[i % len(CYCLE)], "width": 1.8},
            hovertemplate="%{x} · %{y:,.0f} Mt",
        ))
    fig.update_layout(_base_layout(t(lang, "axis.mt"), lang, legend=True))
    vmax = max(df["co2"].max(skipna=True) for df in series.values())
    _apply_ticks(fig, lang, 0, float(vmax))
    return fig


def fig_country_temperature(series: dict[str, pd.DataFrame], lang: str) -> go.Figure:
    """Températures absolues CRU des pays sélectionnés."""
    fig = go.Figure()
    for i, (country, df) in enumerate(series.items()):
        fig.add_trace(go.Scatter(
            x=df["year"], y=df["temp_c"],
            name=fmt_country(country, lang),
            mode="lines",
            line={"color": CYCLE[i % len(CYCLE)], "width": 1.6},
            text=[f"{v:.1f}" for v in df["temp_c"]],
            hovertemplate="%{x} · %{text} °C",
        ))
    fig.update_layout(_base_layout(t(lang, "axis.temperature"), lang, legend=True))
    values = pd.concat([df["temp_c"] for df in series.values()])
    _apply_ticks(fig, lang, float(values.min()), float(values.max()))
    return fig
