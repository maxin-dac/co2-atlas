"""Composants d'interface : thème CSS, typographie, cartes KPI, barre latérale.

Couche de présentation Streamlit ; les couleurs et polices proviennent toutes
de ``co2_atlas.config`` (sources uniques de vérité).

Design « site web public » :
- typographie auto-hébergée — Inter (texte) et Space Grotesk (titres,
  chiffres) servies par ``static/fonts`` via ``server.enableStaticServing`` ;
- barre latérale construite sur ``st.navigation`` (menu avec icônes, état
  actif, routage par URL) ;
- en-tête d'accueil en forme de bannière (``hero``) et conteneurs « cartes »
  pour les graphiques et tableaux.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable

import streamlit as st

from co2_atlas import config, data
from co2_atlas.i18n import DEFAULT_LANG, LANGS, t

CHART_CONFIG: dict = {"displayModeBar": False, "scrollZoom": False}

_CSS_TEMPLATE = """
<style>
  /* --- Typographie auto-hébergée (static/fonts) ---------------------- */
  @font-face {
    font-family: 'Inter';
    font-style: normal;
    font-weight: 100 900;
    font-display: swap;
    src: url('/app/static/fonts/Inter-var-latin.woff2') format('woff2-variations');
  }
  @font-face {
    font-family: 'Space Grotesk';
    font-style: normal;
    font-weight: 300 700;
    font-display: swap;
    src: url('/app/static/fonts/SpaceGrotesk-var-latin.woff2') format('woff2-variations');
  }

  :root {
    --ink: __INK__;
    --surface: __SURFACE__;
    --border: __BORDER__;
    --text: __TEXT__;
    --muted: __MUTED__;
    --accent: __ACCENT__;
    --accent-light: __ACCENT_LIGHT__;
    --warm: __WARM__;
    --accent-rgb: __ACCENT_RGB__;
    --accent-light-rgb: __ACCENT_LIGHT_RGB__;
    --warm-rgb: __WARM_RGB__;
    --font-ui: __FONT_UI__;
    --font-display: __FONT_DISPLAY__;
  }

  html, body, [data-testid="stAppViewContainer"], .stApp,
  [data-testid="stMarkdownContainer"],
  button, input, select, textarea {
    font-family: var(--font-ui);
  }

  .block-container { padding-top: 1.5rem; padding-bottom: 4.5rem; max-width: 1200px; }
  #MainMenu, footer[data-testid="stFooter"] { visibility: hidden; }
  [data-testid="stHeader"] { background: var(--ink); }

  ::-webkit-scrollbar { width: 9px; height: 9px; }
  ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 6px; }
  ::-webkit-scrollbar-track { background: transparent; }

  /* --- Barre latérale ------------------------------------------------- */
  section[data-testid="stSidebar"] {
      background: linear-gradient(180deg, #11161D 0%, var(--ink) 90%);
      border-right: 1px solid var(--border);
      padding-top: 1rem;
  }
  section[data-testid="stSidebar"] hr { border-color: var(--border); }
  section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
      font-size: 11.5px; letter-spacing: 0.08em; text-transform: uppercase;
      color: var(--muted); font-weight: 600;
  }

  /* Sélecteur de langue : pastilles segmentées */
  section[data-testid="stSidebar"] div[role="radiogroup"] { gap: 6px; }
  section[data-testid="stSidebar"] div[role="radiogroup"] label {
      background: rgba(139,152,168,0.09);
      border: 1px solid transparent;
      border-radius: 999px;
      padding: 3px 14px 3px 10px;
      margin: 0;
      font-size: 12.5px; font-weight: 500;
      color: var(--muted);
      transition: all .15s ease;
  }
  section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
      display: none;
  }
  section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
      background: rgba(var(--accent-rgb), 0.38);
      border-color: rgba(var(--accent-light-rgb), 0.45);
      color: var(--text);
  }

  .brand { display: flex; flex-direction: column; gap: 2px;
           padding: 10px 4px 12px; }
  .brand-name { font-family: var(--font-display);
                font-size: 17px; font-weight: 700; letter-spacing: 0.10em;
                color: var(--text); }
  .brand-name .accent { color: var(--accent-light); }
  .brand-tag { font-size: 11px; color: var(--muted); }

  /* Menu de navigation (st.navigation) : liens façon site web */
  [data-testid="stSidebarNav"] { padding-top: 2px; }
  [data-testid="stSidebarNav"] a {
      display: flex; align-items: center; gap: 10px;
      padding: 7px 12px; margin: 1px 0;
      border-radius: 9px;
      border: 1px solid transparent;
      color: var(--muted); font-weight: 500; font-size: 14px;
      transition: background .15s ease, color .15s ease;
  }
  [data-testid="stSidebarNav"] a:hover {
      background: rgba(var(--accent-light-rgb), 0.09);
      color: var(--text);
      text-decoration: none;
  }
  [data-testid="stSidebarNav"] a[aria-current="page"] {
      background: linear-gradient(90deg, rgba(var(--accent-rgb), 0.32), rgba(var(--accent-rgb), 0.08));
      border-color: rgba(var(--accent-light-rgb), 0.30);
      color: var(--text);
  }
  [data-testid="stSidebarNav"] a svg { fill: currentColor; opacity: .92; }

  .dataset-card { border: 1px solid var(--border); border-radius: 10px;
                  padding: 10px 12px; background: rgba(255,255,255,0.02);
                  margin-top: 12px; }
  .dataset-title { font-size: 10.5px; font-weight: 700; letter-spacing: 0.12em;
                   text-transform: uppercase; color: var(--muted);
                   margin-bottom: 6px; }
  .dataset-line { font-size: 11.5px; color: var(--text); line-height: 1.55; }

  .sidebar-footer { display: flex; align-items: center; justify-content: space-between;
                    gap: 10px; padding: 10px 4px 0; }
  .version-chip { font-size: 10.5px; color: var(--muted);
                  font-family: ui-monospace, monospace; }
  .social-links { display: flex; align-items: center; gap: 6px; }
  .social-link { display: inline-flex; align-items: center; justify-content: center;
                 width: 30px; height: 30px; border-radius: 8px;
                 border: 1px solid var(--border);
                 background: rgba(255,255,255,0.02);
                 color: var(--muted);
                 transition: color .15s ease, border-color .15s ease, background .15s ease; }
  .social-link:hover { color: var(--accent-light);
                       border-color: rgba(var(--accent-light-rgb), 0.35);
                       background: rgba(var(--accent-rgb), 0.14); }
  .social-link svg { width: 15px; height: 15px; fill: currentColor; display: block; }

  /* --- En-têtes de page et bannière d'accueil ------------------------- */
  .page-head { padding: 2px 0 6px; margin-bottom: 12px; }
  .eyebrow { font-size: 11px; font-weight: 700; letter-spacing: 0.16em;
             text-transform: uppercase; color: var(--accent-light); }
  .page-head h1 { font-family: var(--font-display);
                  font-size: 28px; font-weight: 700; color: var(--text);
                  margin: 6px 0 8px; line-height: 1.15; letter-spacing: -0.01em; }
  .page-head p { font-size: 14px; color: var(--muted); max-width: 72ch;
                 margin: 0; line-height: 1.5; }

  .hero {
      position: relative; overflow: hidden;
      border: 1px solid var(--border); border-radius: 18px;
      background:
        radial-gradient(900px 320px at 12% -40%, rgba(var(--accent-rgb), 0.40), transparent 62%),
        radial-gradient(700px 280px at 108% 135%, rgba(var(--warm-rgb), 0.12), transparent 55%),
        var(--surface);
      padding: 30px 36px 26px; margin-bottom: 20px;
  }
  .hero h1 { font-family: var(--font-display);
             font-size: 40px; font-weight: 700; color: var(--text);
             line-height: 1.08; margin: 8px 0 12px; letter-spacing: -0.015em; }
  .hero p { font-size: 15px; color: var(--muted); max-width: 74ch;
            margin: 0; line-height: 1.55; }
  .hero .chips { display: flex; gap: 8px; margin-top: 16px; flex-wrap: wrap; }
  .hero .chip { font-size: 11.5px; font-weight: 600; color: var(--accent-light);
                background: rgba(var(--accent-rgb), 0.17);
                border: 1px solid rgba(var(--accent-light-rgb), 0.30);
                padding: 3px 12px; border-radius: 999px; }

  /* --- Cartes KPI ------------------------------------------------------ */
  .kpi-grid { display: grid; gap: 12px; align-items: stretch; margin-bottom: 1rem; }
  .kpi-grid.compact { gap: 10px; }
  .kpi-card { border: 1px solid var(--border); border-radius: 14px;
              background: linear-gradient(180deg, rgba(255,255,255,0.025), transparent 45%),
                          var(--surface);
              padding: 13px 14px; min-width: 0; height: 100%;
              display: flex; flex-direction: column; justify-content: space-between;
              position: relative; overflow: hidden;
              transition: border-color .15s ease; }
  .kpi-card:hover { border-color: rgba(var(--accent-light-rgb), 0.35); }
  .kpi-card::before { content: ""; position: absolute; top: 0; left: 0;
                      width: 36px; height: 3px; border-radius: 0 2px 2px 0;
                      background: linear-gradient(90deg, var(--accent), var(--accent-light)); }
  .kpi-label { font-size: 10.5px; font-weight: 700; letter-spacing: 0.1em;
               text-transform: uppercase; color: var(--muted);
               margin-bottom: 7px; line-height: 1.35; }
  .kpi-value { font-family: var(--font-display);
               font-size: clamp(20px, 1.9vw, 27px); font-weight: 700; color: var(--text);
               font-variant-numeric: tabular-nums; line-height: 1.1; }
  .kpi-unit { font-size: 12px; font-weight: 600; color: var(--muted); }
  .kpi-sub { font-size: 11px; color: var(--muted); margin-top: 7px;
             line-height: 1.4; }
  @media (max-width: 900px) {
    .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
  }

  .section-label { display: flex; align-items: center; gap: 10px;
                   margin: 28px 0 12px; }
  .section-label .bar { width: 16px; height: 2px; border-radius: 2px;
                        background: linear-gradient(90deg, var(--accent), var(--accent-light)); }
  .section-label span { font-family: var(--font-display);
                        font-size: 16px; font-weight: 600; color: var(--text); }

  /* --- Encadrés éditoriaux --------------------------------------------- */
  .callout { border-left: 3px solid var(--accent); border-radius: 0 10px 10px 0;
             background: rgba(var(--accent-rgb), 0.08); padding: 10px 14px; margin: 10px 0; }
  .callout.warn { border-left-color: var(--warm);
                  background: rgba(var(--warm-rgb), 0.07); }
  .callout.source { border-left-color: #3A4655;
                    background: var(--surface); }
  .callout-title { font-size: 11px; font-weight: 700; letter-spacing: 0.08em;
                   text-transform: uppercase; color: var(--accent-light);
                   margin-bottom: 4px; }
  .callout.warn .callout-title { color: var(--warm); }
  .callout.source .callout-title { color: var(--muted); }
  .callout-body { font-size: 12.5px; color: var(--text); line-height: 1.55; }

  /* Les dialogues système de Streamlit restent affichés : le « Page not
     found » éventuel (première visite sur un lien profond mal résolu) doit
     rester fermable — le masquer verrouillerait l'interface en état inert. */

  /* --- Conteneurs « cartes » pour graphiques et tableaux ---------------- */
  [data-testid="stPlotlyChart"] {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 14px; padding: 12px 8px 6px;
  }
  [data-testid="stDataFrame"] {
      background: var(--surface); border: 1px solid var(--border);
      border-radius: 14px; padding: 4px;
  }

  /* --- Pied de page ------------------------------------------------------ */
  .app-footer { border-top: 1px solid var(--border); margin-top: 40px;
                padding-top: 14px;
                display: flex; justify-content: space-between; gap: 18px;
                flex-wrap: wrap; }
  .app-footer .foot-left { font-size: 11.5px; color: var(--muted);
                           line-height: 1.6; max-width: 88ch; }
  .app-footer .foot-right { font-size: 11px; color: var(--muted);
                            font-family: ui-monospace, monospace;
                            white-space: nowrap; }
</style>
"""


def _rgb_triplet(hex_color: str) -> str:
    """Convertit #RRGGBB en triplet « r, g, b » pour les rgba() du CSS."""
    value = hex_color.lstrip("#")
    return ", ".join(str(int(value[i:i + 2], 16)) for i in (0, 2, 4))


def inject_css() -> None:
    """Injecte le thème (couleurs, polices, composants) de l'application."""
    css = (
        _CSS_TEMPLATE
        .replace("__INK__", config.INK)
        .replace("__SURFACE__", config.SURFACE)
        .replace("__BORDER__", config.BORDER)
        .replace("__TEXT__", config.TEXT)
        .replace("__MUTED__", config.MUTED)
        .replace("__ACCENT__", config.ACCENT)
        .replace("__ACCENT_LIGHT__", config.ACCENT_LIGHT)
        .replace("__WARM__", config.WARM)
        .replace("__ACCENT_RGB__", _rgb_triplet(config.ACCENT))
        .replace("__ACCENT_LIGHT_RGB__", _rgb_triplet(config.ACCENT_LIGHT))
        .replace("__WARM_RGB__", _rgb_triplet(config.WARM))
        .replace("__FONT_UI__", config.FONT_UI)
        .replace("__FONT_DISPLAY__", config.FONT_DISPLAY)
    )
    st.markdown(css, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Barre latérale
# ---------------------------------------------------------------------------
def render_sidebar(
    builders: dict[str, tuple[str, str, bool]],
) -> tuple[object, str]:
    """Construit la barre latérale ; retourne (navigation, langue).

    ``builders`` associe chaque clé de page à (script, icône, défaut). La
    page par défaut est enregistrée sans slug : son URL canonique est la
    racine « / ».
    Le sélecteur de langue est rendu en premier : la navigation, la carte de
    sources et la page active adoptent la nouvelle langue dès le même rerun.
    Les widgets exposent des libellés natifs (pas de ``format_func``) pour
    rester testables et robustes.
    """
    lang_labels = {code: t(st.session_state.get("lang", DEFAULT_LANG),
                            f"lang.{code}") for code in LANGS}
    latest = data.latest_year()
    vintage = data.gcb_edition()
    n_countries = len(data.countries())

    if config.LOGO_PATH.exists():
        try:
            st.logo(str(config.LOGO_PATH))
        except Exception:  # logo optionnel, jamais bloquant
            pass

    with st.sidebar:
        # Le sélecteur de langue est rendu en premier : la navigation, la
        # carte de sources et la page active adoptent la nouvelle langue dès
        # le même rerun. Les widgets exposent des libellés natifs (pas de
        # ``format_func``) pour rester testables et robustes.
        lang_value = st.radio(
            t(st.session_state.get("lang", DEFAULT_LANG), "app.lang_label"),
            options=list(lang_labels.values()),
            horizontal=True,
            key="lang_label",
            label_visibility="collapsed",
        )
        lang = next(code for code, value in lang_labels.items() if value == lang_value)
        st.session_state["lang"] = lang

        st.markdown(
            f'<div class="brand"><div class="brand-name">ATLAS <span class="accent">CO2</span></div>'
            f'<div class="brand-tag">{t(lang, "app.tagline", year=latest)}</div></div>',
            unsafe_allow_html=True,
        )

        pages = [
            st.Page(
                page_script,
                title=t(lang, f"nav.{key}"),
                icon=icon,
                **({"default": True} if is_default else {"url_path": key}),
            )
            for key, (page_script, icon, is_default) in builders.items()
        ]
        nav = st.navigation(pages)

        st.markdown(
            '<div class="dataset-card">'
            f'<div class="dataset-title">{t(lang, "app.dataset_label")}</div>'
            f'<div class="dataset-line">{t(lang, "app.source_co2", vintage=vintage)}</div>'
            f'<div class="dataset-line">{t(lang, "app.source_climate")}</div>'
            f'<div class="dataset-line">{t(lang, "app.perimeter", n=n_countries, year=latest)}</div>'
            "</div>",
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="sidebar-footer">'
            f'<div class="version-chip">{t(lang, "app.version")} · '
            f'v{config.APP_VERSION}</div>'
            '<div class="social-links">'
            '<a class="social-link" href="https://www.linkedin.com/maximendacleu" '
            'target="_blank" rel="noopener noreferrer" aria-label="LinkedIn" title="LinkedIn">'
            '<svg viewBox="0 0 24 24" aria-hidden="true">'
            '<path d="M19 3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5'
            'a2 2 0 0 1 2-2h14m-.5 15.5v-5.3a3.26 3.26 0 0 0-3.26-3.26c-.85'
            ' 0-1.84.52-2.28 1.3v-1.11h-2.79v8.37h2.79v-4.93c0-.77.62-1.4'
            ' 1.39-1.4a1.4 1.4 0 0 1 1.4 1.4v4.93h2.75M6.88 8.56a1.68 1.68'
            ' 0 0 0 1.68-1.68c0-.93-.75-1.69-1.68-1.69a1.69 1.69 0 0 0-1.69'
            ' 1.69c0 .93.76 1.68 1.69 1.68m1.39 9.94v-8.37H5.5v8.37h2.77z"/>'
            '</svg>'
            '</a>'
            '<a class="social-link" href="https://www.github.com/maxin-dac" '
            'target="_blank" rel="noopener noreferrer" aria-label="GitHub" title="GitHub">'
            '<svg viewBox="0 0 24 24" aria-hidden="true">'
            '<path d="M12 2A10 10 0 0 0 2 12c0 4.42 2.87 8.17 6.84 9.5.5.08'
            '.66-.23.66-.5v-1.69c-2.77.6-3.36-1.34-3.36-1.34-.46-1.16-1.11'
            '-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03'
            '.87 1.52 2.34 1.07 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25'
            '-4.55-1.11-4.55-4.92 0-1.11.38-2 1.03-2.71-.1-.25-.45-1.29'
            '.1-2.64 0 0 .84-.27 2.75 1.02.79-.22 1.65-.33 2.5-.33.85 0'
            ' 1.71.11 2.5.33 1.91-1.29 2.75-1.02 2.75-1.02.55 1.35.2 2.39'
            '.1 2.64.65.71 1.03 1.6 1.03 2.71 0 3.82-2.34 4.66-4.57 4.91'
            '.36.31.69.92.69 1.85V21c0 .27.16.59.67.5C19.14 20.16 22 16.42'
            ' 22 12A10 10 0 0 0 12 2z"/>'
            '</svg>'
            '</a>'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )
    return nav, lang


# ---------------------------------------------------------------------------
# Blocs de page
# ---------------------------------------------------------------------------
def page_header(eyebrow_key: str, title_key: str, sub_key: str, lang: str,
                **ctx: object) -> None:
    """En-tête de page : surtitre, titre, sous-titre (``ctx`` = placeholders)."""
    st.markdown(
        f'<div class="page-head"><div class="eyebrow">{t(lang, eyebrow_key)}</div>'
        f"<h1>{t(lang, title_key)}</h1>"
        f"<p>{t(lang, sub_key, **ctx)}</p></div>",
        unsafe_allow_html=True,
    )


def hero(eyebrow_key: str, title_key: str, sub_key: str, lang: str,
         chips: Iterable[str] | None = None, **ctx: object) -> None:
    """Bannière d'accueil façon site web : surtitre, grand titre, sous-titre,
    puis pastilles de contexte (année, millésime, périmètre...)."""
    chip_html = "".join(f'<span class="chip">{chip}</span>' for chip in (chips or []))
    st.markdown(
        f'<div class="hero"><div class="eyebrow">{t(lang, eyebrow_key)}</div>'
        f"<h1>{t(lang, title_key)}</h1>"
        f"<p>{t(lang, sub_key, **ctx)}</p>"
        f'<div class="chips">{chip_html}</div></div>',
        unsafe_allow_html=True,
    )


def section(title: str) -> None:
    """Intertitre de section avec filet d'accent."""
    st.markdown(
        f'<div class="section-label"><div class="bar"></div><span>{title}</span></div>',
        unsafe_allow_html=True,
    )


def kpi_row(
    cards: Iterable[dict], lang: str, per_row: int | None = None
) -> None:  # noqa: ARG001
    """Rangée(s) de cartes KPI (label, value, unit, sub).

    Avec ``per_row`` (ex. 4), la liste est découpée en plusieurs rangées
    égales — 7 cartes s'affichent alors en 4 + 3 au lieu d'une rangée
    unique trop étroite ; par défaut, une seule rangée comme auparavant.
    """
    cards = list(cards)
    rows = [cards]
    if per_row:
        rows = [cards[i : i + per_row] for i in range(0, len(cards), per_row)]
    for row in rows:
        grid_class = "kpi-grid compact" if len(row) > 4 else "kpi-grid"
        cards_html = []
        for card in row:
            unit = card.get("unit", "")
            unit_html = f' <span class="kpi-unit">{unit}</span>' if unit else ""
            sub = card.get("sub", "")
            sub_html = f'<div class="kpi-sub">{sub}</div>' if sub else ""
            cards_html.append(
                '<div class="kpi-card">'
                f'<div class="kpi-label">{card["label"]}</div>'
                f'<div class="kpi-value">{card["value"]}{unit_html}</div>'
                f"{sub_html}</div>"
            )
        st.markdown(
            f'<div class="{grid_class}" '
            f'style="grid-template-columns: repeat({len(row)}, minmax(0, 1fr));">'
            f'{"".join(cards_html)}</div>',
            unsafe_allow_html=True,
        )


def callout(kind: str, title: str, body: str) -> None:
    """Encadré éditorial : ``note`` (lecture), ``warn`` (vigilance),
    ``source`` (provenance)."""
    if kind not in {"note", "warn", "source"}:
        raise ValueError(f"kind invalide : {kind}")
    css_class = "" if kind == "note" else f" {kind}"
    st.markdown(
        f'<div class="callout{css_class}">'
        f'<div class="callout-title">{title}</div>'
        f'<div class="callout-body">{body}</div></div>',
        unsafe_allow_html=True,
    )


def footer(lang: str) -> None:
    """Pied de page : sources à gauche, version et licence à droite."""
    st.markdown(
        '<div class="app-footer">'
        f'<div class="foot-left">{t(lang, "app.footer", vintage=data.gcb_edition())}</div>'
        f'<div class="foot-right">v{config.APP_VERSION} · MIT</div>'
        "</div>",
        unsafe_allow_html=True,
    )


def download_button(df, filename: str, lang: str, key: str,
                    formatter: Callable | None = None) -> None:
    """Bouton de téléchargement CSV des données affichées (valeurs brutes)."""
    payload = df if formatter is None else formatter(df)
    st.download_button(
        t(lang, "common.download"),
        data=payload.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv",
        key=key,
    )
