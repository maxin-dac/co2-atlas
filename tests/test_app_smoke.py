
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")
SLUGS = ("overview", "map", "emitters", "per_capita", "mix", "climate", "country")


def _app() -> AppTest:
    return AppTest.from_file(APP, default_timeout=60).run()


def _page_script(slug: str, lang: str) -> None:
    """Corps de script exécuté par AppTest.from_function (imports inclus)."""
    from co2_atlas import pages

    renderers = {
        "overview": pages.overview.render,
        "map": pages.map.render,
        "emitters": pages.emitters.render,
        "per_capita": pages.per_capita.render,
        "mix": pages.mix.render,
        "climate": pages.climate.render,
        "country": pages.country.render,
    }
    renderers[slug](lang)


def test_app_boots_without_exception() -> None:
    at = _app()
    assert not at.exception


def test_sidebar_language_switch_to_english_and_back() -> None:
    at = _app()
    at.radio(key="lang_label").set_value("English").run()
    assert not at.exception
    texts = "\n".join(md.value for md in at.markdown)
    assert "Global emissions" in texts
    at.radio(key="lang_label").set_value("Français").run()
    assert not at.exception
    texts = "\n".join(md.value for md in at.markdown)
    assert "émissions mondiales" in texts


@pytest.mark.parametrize("slug", SLUGS)
def test_app_navigation_to_every_page(slug: str) -> None:
    """Navigation réelle via les scripts de page app_pages/*.py."""
    at = _app()
    at.switch_page(f"app_pages/{slug}.py").run()
    assert not at.exception, f"page en échec : {slug}"


@pytest.mark.parametrize("lang", ["fr", "en"])
@pytest.mark.parametrize("slug", SLUGS)
def test_page_renders_without_exception(slug: str, lang: str) -> None:
    at = AppTest.from_function(
        _page_script, args=(slug, lang), default_timeout=60
    ).run()
    assert not at.exception, f"page en échec : {slug} ({lang})"
