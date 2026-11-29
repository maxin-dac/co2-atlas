"""Constantes applicatives : chemins, palette (fonds noirs, accents bruns),
sources de données.

Toutes les valeurs partagées entre modules vivent ici ; aucun module ne
redéfinit localement une constante de configuration.
"""
from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
CO2_CSV = DATA_DIR / "co2_owid_lean.csv"
TEMPERATURE_CSV = DATA_DIR / "temperature_owid_1850_2025.csv"
LOGO_PATH = REPO_ROOT / "assets" / "logo.png"

APP_NAME = "Atlas CO2"

# Typographie auto-hébergée (streamlit static/ ; cf. layout.py pour le CSS).
# Inter (texte courant) + Space Grotesk (titres et chiffres clés).
FONT_UI = "'Inter', 'Segoe UI', system-ui, sans-serif"
FONT_DISPLAY = "'Space Grotesk', 'Inter', system-ui, sans-serif"

# Source unique de vérité de la version : le fichier VERSION à la racine,
# mis à jour automatiquement par les workflows GitHub Actions.
_VERSION_FILE = REPO_ROOT / "VERSION"
APP_VERSION = _VERSION_FILE.read_text(encoding="utf-8").strip() if _VERSION_FILE.exists() else "0.0.0"

# Palette « analytics sombre » — fonds noirs neutres (inchangés) et accents
# bruns alignés sur le dashboard Power BI : le brun ne touche que les
# éléments d'accent (boutons, menus, logo, séries de graphiques, carte).
INK = "#0E1117"          # fond général (noir neutre)
SURFACE = "#161B22"      # cartes, surfaces secondaires
BORDER = "#262A31"       # filets
TEXT = "#E6EDF3"         # texte principal
MUTED = "#8B98A8"        # texte secondaire
ACCENT = "#A9713C"       # accent principal (brun caramel du dashboard)
ACCENT_LIGHT = "#D9A05B"  # accent clair (survol, sous-lignage)
WARM = "#E8A33D"        # avertissements (or ambré, prolonge le brun)

# Carte choroplèthe : dégradé du clair vers le foncé, construit pour une
# échelle en racine carrée — les teintes caramel/brun ne démarrent qu'après
# le milieu du dégradé, si bien que les petits émetteurs restent proches du
# beige pâle et très éloignés des plus gros (Chine = teinte maximale).
# Terre non documentée en gris sombre neutre.
MAP_SCALE = ["#F7F0E3", "#EAD9B4", "#D5AE71", "#B67E3F", "#8A5520", "#5C3A14"]
GEO_LAND = "#1B2129"
GEO_BORDER = INK

# Décomposition par combustible (identité comptable GCP : somme = co2).
FUEL_COLUMNS: list[str] = [
    "coal_co2",
    "oil_co2",
    "gas_co2",
    "cement_co2",
    "flaring_co2",
    "other_industry_co2",
]

# Libellés exacts des sources dans le CSV température (clés de filtrage).
HADCRUT5_REBASED = (
    "Met Office Hadley Centre - HadCRUT5, rebased to 1861-1890 "
    "(via Our World in Data)"
)
HADCRUT5_1990 = "Met Office Hadley Centre - HadCRUT5 (1961-1990 baseline)"
NOAA_SOURCE = "NOAA NCEI - Climate at a Glance (1901-2000 baseline)"
CRU_SOURCE = "CRU, University of East Anglia - CRU-CY v4.10"

# Base absolue NOAA : moyenne 1901-2000 = 13,9 °C (constante externe).
NOAA_ABSOLUTE_BASE_C = 13.9

# Seuil de population des classements par habitant (écarte les micro-États,
# dont l'empreinte reflète des infrastructures locales, pas un mode de vie).
MIN_POPULATION = 1_000_000

# Provenance (le millésime GCB se déduit de la dernière année de données,
# cf. data.gcb_edition : GCB N couvre les années jusqu'à N-1 incluse).
OWID_REPO_URL = "https://github.com/owid/co2-data"
OWID_CO2_MASTER_URL = "https://raw.githubusercontent.com/owid/co2-data/master/owid-co2-data.csv"
