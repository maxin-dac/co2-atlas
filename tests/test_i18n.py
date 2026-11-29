
from __future__ import annotations

import inspect

import pytest

from co2_atlas import figures, pages
from co2_atlas.i18n import LANGS, TR, t


def test_fr_en_key_parity() -> None:
    """Chaque clé existe dans les deux langues, sans doublon interne."""
    for lang in LANGS:
        keys = list(TR[lang].keys())
        assert len(keys) == len(set(keys)), f"doublons de clés en {lang}"
    assert set(TR["fr"].keys()) == set(TR["en"].keys())


def test_known_key_lookup() -> None:
    """La fonction t() traduit et formate les paramètres."""
    assert t("fr", "emitters.fig_title", n=10, year=2025) == "Top 10 émetteurs — 2025"
    assert t("en", "emitters.fig_title", n=5, year=1995) == "Top 5 emitters — 1995"


def test_missing_key_raises() -> None:
    """Une clé inconnue lève une erreur explicite (pas de texte fantôme)."""
    with pytest.raises(KeyError):
        t("fr", "key.that.does.not.exist")


def test_fr_en_placeholder_parity() -> None:
    """Chaque clé expose les mêmes placeholders nommés en FR et en EN.

    Une divergence rendrait une langue incomplète après formatage
    (année, millésime, nombre de pays, écart...).
    """
    import string

    formatter = string.Formatter()

    def names(text: str) -> set[str]:
        return {field for _, field, _, _ in formatter.parse(text) if field}

    for key in TR["fr"]:
        fr_names = names(TR["fr"][key])
        en_names = names(TR["en"][key])
        assert fr_names == en_names, (
            f"placeholders divergents pour {key} : FR {fr_names} vs EN {en_names}"
        )


def test_pages_and_figures_use_known_keys() -> None:
    """Toutes les clés citées dans le code source existent dans TR."""
    import re

    sources = [inspect.getsource(m) for m in
               (pages.overview, pages.map, pages.emitters, pages.per_capita,
                pages.mix, pages.climate, pages.country, figures)]
    pattern = re.compile(r'["\']([a-z_]+\.[a-z_0-9]+)["\']')
    for source in sources:
        for key in pattern.findall(source):
            if "." in key and key.split(".")[0] in {
                "app", "nav", "lang", "common", "fuel", "axis", "overview",
                "map", "emitters", "per_capita", "mix", "climate", "country",
            }:
                assert key in TR["fr"], f"clé absente en FR : {key}"
                assert key in TR["en"], f"clé absente en EN : {key}"
