"""Formatage des nombres et noms de pays par langue.

FR : 38 995,1 — EN : 38,995.1. Les noms de pays usuels sont traduits en
français ; les autres restent au libellé anglais de la source (OWID).
"""
from __future__ import annotations

import math

# Libellés OWID (anglais) -> français, pour les pays les plus courants.
# Hors de ce dictionnaire, le nom anglais de la source est affiché tel quel.
COUNTRY_FR: dict[str, str] = {
    "Algeria": "Algérie",
    "Argentina": "Argentine",
    "Australia": "Australie",
    "Austria": "Autriche",
    "Bahrain": "Bahreïn",
    "Bangladesh": "Bangladesh",
    "Belgium": "Belgique",
    "Brazil": "Brésil",
    "Canada": "Canada",
    "Chile": "Chili",
    "China": "Chine",
    "Colombia": "Colombie",
    "Czechia": "Tchéquie",
    "Denmark": "Danemark",
    "Ecuador": "Équateur",
    "Egypt": "Égypte",
    "Ethiopia": "Éthiopie",
    "Finland": "Finlande",
    "France": "France",
    "Germany": "Allemagne",
    "Ghana": "Ghana",
    "Greece": "Grèce",
    "Hong Kong": "Hong Kong",
    "Hungary": "Hongrie",
    "India": "Inde",
    "Indonesia": "Indonésie",
    "Iran": "Iran",
    "Iraq": "Irak",
    "Ireland": "Irlande",
    "Israel": "Israël",
    "Italy": "Italie",
    "Japan": "Japon",
    "Kazakhstan": "Kazakhstan",
    "Kenya": "Kenya",
    "Kuwait": "Koweït",
    "Libya": "Libye",
    "Malaysia": "Malaisie",
    "Mexico": "Mexique",
    "Morocco": "Maroc",
    "Netherlands": "Pays-Bas",
    "New Zealand": "Nouvelle-Zélande",
    "Nigeria": "Nigéria",
    "North Korea": "Corée du Nord",
    "Norway": "Norvège",
    "Oman": "Oman",
    "Pakistan": "Pakistan",
    "Peru": "Pérou",
    "Philippines": "Philippines",
    "Poland": "Pologne",
    "Portugal": "Portugal",
    "Qatar": "Qatar",
    "Romania": "Roumanie",
    "Russia": "Russie",
    "Saudi Arabia": "Arabie saoudite",
    "Singapore": "Singapour",
    "South Africa": "Afrique du Sud",
    "South Korea": "Corée du Sud",
    "Spain": "Espagne",
    "Sweden": "Suède",
    "Switzerland": "Suisse",
    "Taiwan": "Taïwan",
    "Thailand": "Thaïlande",
    "Tunisia": "Tunisie",
    "Turkey": "Turquie",
    "Ukraine": "Ukraine",
    "United Arab Emirates": "Émirats arabes unis",
    "United Kingdom": "Royaume-Uni",
    "United States": "États-Unis",
    "Uzbekistan": "Ouzbékistan",
    "Venezuela": "Venezuela",
    "Vietnam": "Vietnam",
    "World": "Monde",
}


def fmt_num(value: float | None, lang: str = "fr", decimals: int = 1) -> str:
    """Formate un nombre avec les séparateurs de la langue demandée."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "—"
    text = f"{value:,.{decimals}f}"
    if lang == "fr":
        text = text.replace(",", "\u202f").replace(".", ",")
    return text


def fmt_pct(value: float | None, lang: str = "fr", decimals: int = 1) -> str:
    """Formate un pourcentage (valeur déjà en points, ex. 12,4)."""
    return fmt_num(value, lang, decimals) + "\u202f%"


def fmt_signed(value: float | None, lang: str = "fr", decimals: int = 2) -> str:
    """Formate une valeur signée (anomalies : +1,41 °C)."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "—"
    return ("+" if value > 0 else "") + fmt_num(value, lang, decimals)


def fmt_year(value: float | None) -> str:
    """Formate une année en entier (pas de séparateur de milliers)."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "—"
    return str(int(value))


def fmt_country(value: str, lang: str = "en") -> str:
    """Nom de pays affiché : traduit en français si le libellé est connu."""
    if lang == "fr":
        return COUNTRY_FR.get(value, value)
    return value
