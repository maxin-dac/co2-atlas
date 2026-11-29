
from __future__ import annotations

import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

from co2_atlas import config, versioning

REPO = Path(__file__).resolve().parents[1]


def test_parse_version_accepts_valid_strings() -> None:
    """Triplet major.minor.patch, avec préfixe v et espaces tolérés."""
    assert versioning.parse_version("1.2.3") == (1, 2, 3)
    assert versioning.parse_version(" v2.0.1\n") == (2, 0, 1)


@pytest.mark.parametrize("bad", ["1.2", "1.2.3.4", "a.b.c", "", "1..3"])
def test_parse_version_rejects_invalid_strings(bad: str) -> None:
    with pytest.raises(versioning.InvalidVersion):
        versioning.parse_version(bad)


def test_bump_levels() -> None:
    """patch incrémente le dernier chiffre ; minor/major remettent à zéro."""
    assert versioning.bump("1.2.3", "patch") == "1.2.4"
    assert versioning.bump("1.2.3", "minor") == "1.3.0"
    assert versioning.bump("1.2.3", "major") == "2.0.0"


def test_bump_rejects_unknown_level() -> None:
    with pytest.raises(versioning.InvalidVersion):
        versioning.bump("1.2.3", "hotfix")


# --- Cohérence des fichiers du dépôt ---------------------------------------
def test_version_file_matches_app_version() -> None:
    """Le fichier VERSION est la source unique lue par config.APP_VERSION."""
    assert versioning.read_version(REPO) == config.APP_VERSION
    versioning.parse_version(config.APP_VERSION)  # doit être un semver valide


def test_changelog_head_matches_version_file() -> None:
    """La première entrée du CHANGELOG correspond au fichier VERSION."""
    head = (REPO / versioning.CHANGELOG_FILE).read_text(encoding="utf-8")
    match = re.search(r"^## \[(\d+\.\d+\.\d+)\]", head, re.MULTILINE)
    assert match, "aucune entrée '## [x.y.z]' en tête du CHANGELOG"
    assert match.group(1) == versioning.read_version(REPO)


def test_changelog_documented_levels() -> None:
    """Les conventions major/minor/patch sont documentées dans l'en-tête."""
    intro = (REPO / versioning.CHANGELOG_FILE).read_text(encoding="utf-8").split("## [", 1)[0]
    for word in ("minor", "patch", "major"):
        assert word in intro


# --- Lecture / écriture (répertoires temporaires) ---------------------------
def test_write_then_read_version_roundtrip(tmp_path: Path) -> None:
    versioning.write_version(tmp_path, "3.1.4")
    assert (tmp_path / versioning.VERSION_FILE).read_text(encoding="utf-8") == "3.1.4\n"
    assert versioning.read_version(tmp_path) == "3.1.4"


def test_write_version_rejects_invalid_value(tmp_path: Path) -> None:
    with pytest.raises(versioning.InvalidVersion):
        versioning.write_version(tmp_path, "not-a-version")


def test_prepend_changelog_orders_newest_first(tmp_path: Path) -> None:
    """Nouvelle entrée : après l'intro, avant les anciennes ; message tronqué
    à sa première ligne."""
    path = tmp_path / versioning.CHANGELOG_FILE
    path.write_text(
        "# Changelog\n\nIntro du journal.\n\n## [1.0.0] — 2026-11-01\n- Initial.\n",
        encoding="utf-8",
    )
    versioning.prepend_changelog(
        tmp_path, "1.1.0", date(2026, 12, 2), "Rafraîchissement des données\nsur deux lignes"
    )
    text = path.read_text(encoding="utf-8")
    assert text.index("Intro du journal.") < text.index("## [1.1.0]") < text.index("## [1.0.0]")
    assert "Rafraîchissement des données" in text
    assert "sur deux lignes" not in text
    assert "[1.1.0] — 2026-12-02" in text


def test_prepend_changelog_creates_missing_file(tmp_path: Path) -> None:
    versioning.prepend_changelog(tmp_path, "0.1.0", date(2026, 1, 1), "Première entrée")
    text = (tmp_path / versioning.CHANGELOG_FILE).read_text(encoding="utf-8")
    assert text.startswith("# Changelog")
    assert "## [0.1.0]" in text


# --- CLI (fumée) -------------------------------------------------------------
def test_bump_version_cli_help() -> None:
    """La CLI expose ses niveaux d'incrémentation."""
    result = subprocess.run(
        [sys.executable, "scripts/bump_version.py", "--help"],
        cwd=REPO, capture_output=True, text=True, timeout=120,
    )
    assert result.returncode == 0
    output = result.stdout + result.stderr
    for level in ("major", "minor", "patch"):
        assert level in output
