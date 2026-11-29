"""Versionnement sémantique du projet : fichier VERSION + CHANGELOG.md.

La version vit dans un fichier ``VERSION`` à la racine (source unique de
vérité, lue par ``co2_atlas.config.APP_VERSION`` et par pyproject.toml via
``[tool.setuptools.dynamic]``). Les workflows GitHub Actions appellent
``scripts/bump_version.py``, simple enrobage CLI des fonctions pures de ce
module — tout est donc testable sans runtime.

Conventions du projet :
- rafraîchissement des données (workflow Data refresh) -> ``minor`` ;
- chaque push humain sur ``main`` (workflow Version bump) -> ``patch`` ;
- rupture de compatibilité -> ``major``, incrémentée à la main.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

VERSION_FILE = "VERSION"
CHANGELOG_FILE = "CHANGELOG.md"

DEFAULT_MESSAGES: dict[str, str] = {
    "major": "Rupture de compatibilité",
    "minor": "Mise à jour des données",
    "patch": "Mise à jour du code",
}

_LEVELS = ("major", "minor", "patch")


class InvalidVersion(ValueError):
    """Chaîne de version non conforme à ``major.minor.patch``."""


def parse_version(text: str) -> tuple[int, int, int]:
    """Convertit ``"1.2.3"`` (éventuellement préfixée ``v``) en triplet."""
    cleaned = text.strip().removeprefix("v")
    parts = cleaned.split(".")
    if len(parts) != 3 or not all(p.isdigit() for p in parts):
        raise InvalidVersion(f"version invalide : {text!r}")
    return tuple(int(p) for p in parts)  # type: ignore[return-value]


def format_version(version: tuple[int, int, int]) -> str:
    """Formate un triplet en ``major.minor.patch``."""
    return ".".join(str(part) for part in version)


def bump(version: str, level: str) -> str:
    """Incrémente la version au niveau demandé ; ``minor`` et ``major``
    remettent les niveaux inférieurs à zéro."""
    if level not in _LEVELS:
        raise InvalidVersion(f"niveau de version inconnu : {level!r} (attendu : {_LEVELS})")
    major, minor, patch = parse_version(version)
    bumped = {
        "major": (major + 1, 0, 0),
        "minor": (major, minor + 1, 0),
        "patch": (major, minor, patch + 1),
    }[level]
    return format_version(bumped)


def read_version(repo: Path) -> str:
    """Lit la version courante depuis le fichier ``VERSION`` du dépôt."""
    return (repo / VERSION_FILE).read_text(encoding="utf-8").strip()


def write_version(repo: Path, version: str) -> None:
    """Écrit la version dans ``VERSION`` (avec saut de ligne final)."""
    parse_version(version)  # refuse d'écrire une version invalide
    (repo / VERSION_FILE).write_text(f"{version}\n", encoding="utf-8")


def changelog_entry(version: str, day: date, message: str) -> str:
    """Bloc Markdown d'une entrée (première ligne du message seulement)."""
    first_line = message.strip().splitlines()[0] if message.strip() else ""
    return f"## [{version}] — {day.isoformat()}\n- {first_line}\n\n"


def prepend_changelog(repo: Path, version: str, day: date, message: str) -> None:
    """Insère l'entrée au sommet du journal (après l'en-tête du fichier).

    Crée ``CHANGELOG.md`` s'il n'existe pas encore.
    """
    path = repo / CHANGELOG_FILE
    text = path.read_text(encoding="utf-8") if path.exists() else "# Changelog\n"
    entry = changelog_entry(version, day, message)
    marker = "\n## ["
    if marker in text:
        text = text.replace(marker, f"\n{entry}## [", 1)
    else:
        text = text.rstrip("\n") + "\n\n" + entry
    path.write_text(text, encoding="utf-8")
