"""Atlas CO2 — application d'exploration des émissions mondiales et du climat.

Package applicatif Streamlit bilingue (FR/EN), données OWID embarquées.
"""
from pathlib import Path

# Source unique de vérité : le fichier VERSION à la racine du dépôt,
# mis à jour automatiquement par les workflows GitHub Actions.
_VERSION_FILE = Path(__file__).resolve().parents[1] / "VERSION"
__version__: str = _VERSION_FILE.read_text(encoding="utf-8").strip() if _VERSION_FILE.exists() else "0.0.0"
