# Atlas CO2

> English version: [README.md](README.md)

Tableau de bord analytique bilingue consacré à l'évolution des émissions mondiales de CO2 fossile (1750-2025) et au réchauffement climatique (1850-2025), fondé sur les séries de référence de *Our World in Data* / *Global Carbon Budget* et des principaux observatoires climatiques.

Interface bilingue 🇫🇷/🇬🇧 · 223 pays et territoires · 7 vues interactives · séries 1750-2025 · exports CSV · jumeau Power BI.

![aperçu](docs/aperçu.png)

<p align="left">
  <img src="https://img.shields.io/badge/Power%20BI-Jumeau%20reporting-F2C811?style=flat&logo=powerbi&logoColor=white" alt="Power BI" />
  <a href="https://github.com/maxin-dac/co2-atlas/tags"><img src="https://img.shields.io/github/v/tag/maxin-dac/co2-atlas?label=version&logo=github" alt="Version actuelle" /></a>
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Streamlit-1.49%2B-FF4B4B?style=flat&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/pandas-2.x-150458?style=flat&logo=pandas&logoColor=white" alt="pandas" />
  <img src="https://img.shields.io/badge/Plotly-5.24%2B-636AFD?style=flat&logo=plotly&logoColor=white" alt="Plotly" />
  <img src="https://img.shields.io/badge/OWID-Global_Carbon_Budget-00693E?style=flat&logo=database&logoColor=white" alt="OWID Global Carbon Budget" />
  <img src="https://img.shields.io/badge/Climate-HadCRUT5_%7C_NOAA_%7C_CRU-003C71?style=flat&logo=database&logoColor=white" alt="Climate datasets" />
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=flat&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/CI-GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white" alt="CI" />
  <img src="https://img.shields.io/badge/Bilingual-FR_%7C_EN-008080?style=flat&logo=translate&logoColor=white" alt="Bilingual" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=flat&logo=opensourceinitiative&logoColor=white" alt="License" />
</p>

## Table des matières

- [Objet de l'application](#objet-de-lapplication)
- [Questions auxquelles répond le projet](#questions-auxquelles-répond-le-projet)
- [Sept vues d'analyse](#sept-vues-danalyse)
- [Analyse exploratoire des données (EDA)](#analyse-exploratoire-des-données-eda)
- [Provenance des données](#provenance-des-données)
- [Principes méthodologiques](#principes-méthodologiques)
- [Limites assumées](#limites-assumées)
- [Démonstration en ligne](#démonstration-en-ligne)
- [Installation locale](#installation-locale)
- [Structure du projet](#structure-du-projet)
- [Actualisation des données](#actualisation-des-données)
- [Qualité et tests](#qualité-et-tests)
- [Jumeau Power BI](#jumeau-power-bi)
- [Auteur](#auteur)
- [Licence](#licence)

## Objet de l'application

Atlas CO2 réunit dans une même interface les émissions mondiales de CO2 fossile depuis 1750 et les séries climatiques observées depuis 1850, pour 223 pays et territoires. Les données proviennent d'*Our World in Data* / *Global Carbon Budget*, de Met Office HadCRUT5, de NOAA NCEI et de CRU-CY.

## Questions auxquelles répond le projet

**Combien de CO2 le monde émet-il, et comment ces émissions ont-elles évolué ?**
La vue d'accueil retrace les émissions annuelles de 1750 à 2025, leur cumul depuis l'ère industrielle et les événements qui ont marqué la trajectoire mondiale : Grande Dépression, fin de la Seconde Guerre mondiale, chocs pétroliers, transition post-soviétique, crise financière de 2008, creux du Covid-19 en 2020. Elle montre aussi comment la répartition mondiale par combustible a évolué.

**Quels pays émettent le plus, et comment leur poids a-t-il évolué ?**
La carte mondiale et le classement des top émetteurs donnent, pour l'année choisie, les émissions de chaque pays et leur part du total mondial. En faisant varier l'année, on suit l'évolution du classement et du poids des grands émetteurs.

**Qui sont les plus gros émetteurs par habitant ?**
La vue par habitant classe les émissions rapportées à la population (en tonnes de CO2 par habitant) et les met en regard du rang en volume. Les pays en tête de ce classement diffèrent de ceux qui dominent en volume, et un seuil d'un million d'habitants évite que les micro-États ne faussent la lecture.

**D'où viennent les émissions d'un pays ?**
La vue mix énergétique décompose les émissions par source (charbon, pétrole, gaz naturel, ciment, torchage, autre industrie) pour le monde ou pour un pays donné, sur la période choisie. Elle permet aussi de superposer la trajectoire incluant le changement d'usage des sols pour en mesurer le poids.

**De combien le monde s'est-il réchauffé ?**
La vue climat compare les principales séries mondiales d'anomalies de température (HadCRUT5, NOAA NCEI) depuis 1850, avec plusieurs références de calcul, ainsi que la température absolue estimée par la NOAA.

**Quelle est la situation d'un pays en particulier ?**
La fiche pays rassemble ses émissions actuelles, sa part mondiale, ses rangs en volume et par habitant, son pic historique et l'année où il a été atteint. Elle permet de comparer jusqu'à huit pays sur la durée et de croiser leurs trajectoires d'émissions avec la température locale observée (CRU-CY, depuis 1901).

Les vues se pilotent par année, pays ou période, et les classements et comparaisons peuvent être exportés en CSV.

## Sept vues d'analyse

- **Accueil** (`overview`) : synthèse mondiale, 4 indicateurs clés, courbe historique depuis 1750 et empilement par combustible.
- **Carte mondiale** (`map`) : carte choroplèthe interactive paramétrable par année et par métrique (volume total ou par habitant).
- **Top émetteurs** (`emitters`) : classement des principaux pays émetteurs pour l'année choisie et part du total mondial.
- **Par habitant** (`per_capita`) : palmarès des émissions par habitant et mise en regard du rang en volume.
- **Mix énergétique** (`mix`) : répartition par combustible (charbon, pétrole, gaz, ciment, torchage, autre industrie) à l'échelle mondiale ou par pays.
- **Climat** (`climate`) : évolution des anomalies de température globale (HadCRUT5, NOAA NCEI) depuis 1850.
- **Analyse pays** (`country`) : fiche détaillée du premier pays sélectionné (CO2, par habitant, part mondiale, rang volume, rang par habitant, pic historique, année du pic), trajectoires comparées, tableau récapitulatif exportable en CSV et températures locales CRU-CY.

## Analyse exploratoire des données (EDA)

Le projet comprend également un notebook Jupyter et son export PDF pour approfondir l'analyse exploratoire des données (EDA), en complément du tableau de bord interactif :

- [Ouvrir le notebook Jupyter](jupyternotebook/co2_atlas_analysis.ipynb)
- [Consulter le notebook au format PDF](<jupyternotebook/co2_atlas_an… - JupyterLab.pdf>)

## Provenance des données

| Source | Contenu |
| --- | --- |
| Our World in Data / Global Carbon Budget | Émissions annuelles de CO2 fossile (par pays et Monde), par habitant et par combustible, 1750-2025 (`data/co2_owid_lean.csv`) |
| Met Office HadCRUT5 & NOAA NCEI | Séries annuelles d'anomalies thermiques mondiales, 1850-2025 (`data/temperature_owid_1850_2025.csv`) |
| CRU-CY (Climatic Research Unit) | Séries nationales de température moyenne annuelle des surfaces terrestres, 1901-2025 |

## Principes méthodologiques

- Les séries embarquées couvrent le CO2 de combustion fossile (charbon, pétrole, gaz), le ciment et le torchage ; le changement d'affectation des terres (*LULUCF*) est conservé séparément dans les colonnes dédiées et exclu des totaux fossiles par défaut.
- Les agrégats supra-nationaux (continents, groupes de revenus, entités non ISO-3 hormis `World`) sont filtrés lors de la construction du jeu allégé afin d'éviter les doubles comptes dans les classements et cartes.
- Aucune donnée manquante n'est interpolée : les années ou pays sans mesure publiée restent absents des calculs et sont signalés par un tiret dans les tableaux.
- L'interface est intégralement bilingue (français / anglais) via un dictionnaire plat testé en parité (`co2_atlas/i18n.py`).

## Limites assumées

- Les séries de température nationale (CRU-CY) ne couvrent que les surfaces terrestres ; les micro-États insulaires ou certains territoires peuvent ne pas disposer de série locale dédiée.
- Les chiffres de la dernière année disponible peuvent faire l'objet de révisions ultérieures par le *Global Carbon Budget*.
- L'application est un outil d'exploration et de visualisation descriptive ; elle ne réalise ni prévision climatique ni modélisation économétrique.

## Démonstration en ligne

<a href="https://carbonatlas.streamlit.app/" target="_blank"><img src="https://img.shields.io/badge/▶_Live_Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo" /></a> sur Streamlit Cloud

## Installation locale

```bash
git clone https://github.com/maxin-dac/co2-atlas.git
cd co2-atlas
pip install -r requirements.txt
streamlit run app.py
```

### Avec Docker

```bash
docker build -t co2-atlas .
docker run -p 8501:8501 co2-atlas
```

## Structure du projet

```
co2-atlas/
├── app.py                  # Point d'entrée Streamlit (configuration, barre latérale, routage)
├── app_pages/              # Scripts de pages st.Page (overview, map, emitters, per_capita, mix, climate, country)
├── co2_atlas/
│   ├── config.py           # Palette, typographie, chemins et constantes
│   ├── data.py             # Chargement CSV, filtres, classements, parts mondiales, pics
│   ├── figures.py          # Graphiques Plotly et thème visuel unifié
│   ├── formatting.py       # Formatage numérique, unités et noms de pays FR/EN
│   ├── i18n.py             # Dictionnaire bilingue FR/EN
│   ├── layout.py           # CSS injecté, barre latérale, en-têtes, grilles KPI, pied de page
│   ├── versioning.py       # Lecture de la version depuis VERSION
│   └── pages/              # Logique de rendu des 7 vues
├── scripts/
│   ├── build_dataset.py    # Reconstruction du jeu allégé depuis le master OWID CO2
│   ├── bump_version.py     # Incrémentation sémantique (VERSION + CHANGELOG.md)
│   ├── make_logo.py        # Génération du logo
│   └── qa_screenshot.py    # Contrôle visuel automatisé
├── powerbi/
│   ├── co2_dashboard.pbix  # Rapport Power BI
│   └── data/               # Tables CSV/XLSX sources pour Power BI
├── data/                   # Jeux de données versionnés (CO2 OWID & températures 1850-2025)
├── jupyternotebook/        # Notebook d'analyse exploratoire et export PDF
├── docs/                   # Captures d'écran (aperçu.png, overview.png)
├── static/fonts/           # Polices locales (Inter, Space Grotesk)
├── assets/                 # Logo de l'application
├── tests/                  # Suite pytest (données, figures, i18n, versioning, AppTest smoke)
├── .github/workflows/      # ci.yml (ruff + pytest + Docker), data-refresh.yml, version-bump.yml
├── CHANGELOG.md            # Journal des versions (Keep a Changelog)
├── Dockerfile
├── pyproject.toml
├── README.md / README.fr.md
├── requirements.txt
└── VERSION
```

## Actualisation des données

```bash
python scripts/build_dataset.py
```

Le workflow GitHub Actions `.github/workflows/data-refresh.yml` reconstruit automatiquement `data/co2_owid_lean.csv` depuis la source *Our World in Data* chaque mois (le 2 à 06h30 UTC), exécute les tests de non-régression (`pytest -m "not control"`), incrémente la version mineure et publie un tag si le jeu de données a évolué.

## Qualité et tests

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```

- `tests/test_data.py` : intégrité du jeu de données, filtres ISO-3, calculs de rangs et parts mondiales.
- `tests/test_figures.py` : validation des figures Plotly générées.
- `tests/test_i18n.py` : parité stricte des clés FR/EN et complétude des traductions.
- `tests/test_versioning.py` : cohérence `VERSION` / `CHANGELOG.md`.
- `tests/test_app_smoke.py` : tests de fumée `AppTest` sur la navigation, le changement de langue et les 7 pages.

## Jumeau Power BI

> En français uniquement

![powerbi](docs/aperçu_powerbi.png)

En complément de l'application Streamlit interactive, un rapport Power BI (`powerbi/co2_dashboard.pbix`) restitue les mêmes indicateurs d'émissions mondiales, de mix énergétique et de températures annuelles à partir des tables regroupées dans `powerbi/data/` :

| Fichier `powerbi/data/` | Contenu |
| --- | --- |
| `owid_co2_latest_release.csv` | Série complète des émissions de CO2 par pays et combustible |
| `temperature_annual_1850_2025.csv` | Anomalies et températures annuelles 1850-2025 |
| `visualizing_global_CO2_emissions_data_dictionary.xlsx` | Dictionnaire des variables et métadonnées |

## Auteur

Maxime NDACLEU - Data Analyst & BI

<p align="left">
  <a href="https://github.com/maxin-dac"><img src="https://img.shields.io/badge/GitHub-maxin--dac-181717?style=flat&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/maximendacleu"><img src="https://img.shields.io/badge/LinkedIn-maximendacleu-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
</p>

## Licence

MIT. Les séries d'émissions proviennent de *Our World in Data* / *Global Carbon Budget* ; les séries climatiques proviennent de Met Office HadCRUT5, NOAA NCEI et CRU-CY.
