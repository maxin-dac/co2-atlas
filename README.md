# Atlas CO2

> Version française : [README.fr.md](README.fr.md)

Bilingual analytical dashboard tracking global fossil CO2 emissions (1750-2025) and climate warming (1850-2025), built on *Our World in Data* / *Global Carbon Budget* series and leading climate observatories.

Bilingual interface 🇫🇷/🇬🇧 · 223 countries & territories · 7 interactive views · 1750-2025 series · CSV exports · Power BI twin.

![overview](docs/overview.png)

<p align="left">
  <img src="https://img.shields.io/badge/Power%20BI-Reporting%20Twin-F2C811?style=flat&logo=powerbi&logoColor=white" alt="Power BI" />
  <a href="https://github.com/maxin-dac/co2-atlas/tags"><img src="https://img.shields.io/github/v/tag/maxin-dac/co2-atlas?label=version&logo=github" alt="Current version" /></a>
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

## Table of Contents

- [Purpose](#purpose)
- [Questions the Project Answers](#questions-the-project-answers)
- [Seven Analytical Views](#seven-analytical-views)
- [Exploratory Data Analysis](#exploratory-data-analysis)
- [Data Sources](#data-sources)
- [Methodological Principles](#methodological-principles)
- [Known Limitations](#known-limitations)
- [Live Demo](#live-demo)
- [Local Setup](#local-setup)
- [Project Structure](#project-structure)
- [Data Refresh](#data-refresh)
- [Quality & Tests](#quality--tests)
- [Power BI Twin](#power-bi-twin)
- [Author](#author)
- [License](#license)

## Purpose

Atlas CO2 brings global fossil CO2 emissions since 1750 and observed climate series since 1850 together in one interface, covering 223 countries and territories. The data come from *Our World in Data* / *Global Carbon Budget*, the Met Office HadCRUT5, NOAA NCEI, and CRU-CY.

## Questions the Project Answers

**How much CO2 does the world emit, and how have emissions changed?**
The overview page tracks annual emissions from 1750 to 2025, cumulative emissions since the industrial era, and the events that shaped the global curve: the Great Depression, the end of the Second World War, the oil crises, the post-Soviet transition, the 2008 financial crisis, and the COVID-19 dip in 2020. It also shows how the global fuel mix has changed.

**Which countries emit the most, and how has their weight changed?**
The world map and the top emitters ranking show, for the selected year, each country's emissions and its share of the global total. Moving through the years shows how the ranking and the weight of major emitters have changed.

**Who are the largest emitters per capita?**
The per-capita view ranks emissions per inhabitant (in tonnes of CO2 per capita) and sets them against the total volume rank. The countries leading this ranking differ from those dominating in volume, and a one-million-inhabitant threshold prevents micro-states from distorting the comparison.

**Where do a country's emissions come from?**
The energy mix view breaks emissions down by source (coal, oil, natural gas, cement, flaring, other industry) for the world or for a selected country, over the chosen period. It can also overlay the land-use change trajectory to show its weight.

**How much has the world warmed?**
The climate view compares the main global temperature anomaly series (HadCRUT5, NOAA NCEI) since 1850 across several baselines, alongside NOAA's estimated absolute temperature.

**What is the situation of a particular country?**
The country profile brings together current emissions, world share, volume and per-capita ranks, historical peak, and peak year. It compares up to eight countries over time and sets their emission trajectories against observed local temperature (CRU-CY, since 1901).

Views are driven by year, country, or period selectors, and rankings and comparisons can be exported to CSV.

## Seven Analytical Views

- **Overview** (`overview`): global summary, 4 key metrics, historical curve since 1750, and stacked fuel breakdown.
- **World Map** (`map`): interactive choropleth map configurable by year and metric (total volume or per capita).
- **Top Emitters** (`emitters`): ranking of top emitting countries for the selected year and share of the global total.
- **Per Capita** (`per_capita`): per-inhabitant emissions ranking contrasted with total volume rank.
- **Energy Mix** (`mix`): fuel-by-fuel breakdown (coal, oil, gas, cement, flaring, other industry) globally or by country.
- **Climate** (`climate`): global temperature anomaly trends (HadCRUT5, NOAA NCEI) since 1850.
- **Country Analysis** (`country`): detailed profile for the primary selected country (CO2, per capita, world share, volume rank, per-capita rank, historical peak, peak year), multi-country trajectories, summary table with CSV export, and local CRU-CY temperature series.

## Exploratory Data Analysis

The project also includes a Jupyter notebook and its PDF export for a deeper exploratory data analysis (EDA), complementing the interactive dashboard:

- [Open the Jupyter notebook](jupyternotebook/co2_atlas_analysis.ipynb)
- [View the notebook PDF](<jupyternotebook/co2_atlas_an… - JupyterLab.pdf>)

## Data Sources

| Source | Content |
| --- | --- |
| Our World in Data / Global Carbon Budget | Annual fossil CO2 emissions (country & World), per-capita and by fuel, 1750-2025 (`data/co2_owid_lean.csv`) |
| Met Office HadCRUT5 & NOAA NCEI | Annual global temperature anomaly series, 1850-2025 (`data/temperature_owid_1850_2025.csv`) |
| CRU-CY (Climatic Research Unit) | National annual mean land-surface temperature series, 1901-2025 |

## Methodological Principles

- Bundled series cover fossil combustion CO2 (coal, oil, gas), cement, and flaring; land-use change (*LULUCF*) is stored separately in dedicated columns and excluded from default fossil totals.
- Supra-national aggregates (continents, income groups, non-ISO-3 entities except `World`) are filtered out during lean dataset construction to prevent double-counting in rankings and maps.
- Missing values are never interpolated: years or countries without published measurements remain absent from calculations and are marked with a dash in tables.
- The interface is fully bilingual (English / French) through a flat, parity-tested translation dictionary (`co2_atlas/i18n.py`).

## Known Limitations

- National temperature series (CRU-CY) cover land surfaces only; some island micro-states or territories may lack a dedicated local series.
- Figures for the latest available year are subject to subsequent revisions by the *Global Carbon Budget*.
- The application is a descriptive exploration and visualization tool; it does not perform climate forecasting or econometric modeling.

## Live Demo

<a href="https://carbonatlas.streamlit.app/" target="_blank"><img src="https://img.shields.io/badge/▶_Live_Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live Demo" /></a> on Streamlit Cloud

## Local Setup

```bash
git clone https://github.com/maxin-dac/co2-atlas.git
cd co2-atlas
pip install -r requirements.txt
streamlit run app.py
```

### With Docker

```bash
docker build -t co2-atlas .
docker run -p 8501:8501 co2-atlas
```

## Project Structure

```
co2-atlas/
├── app.py                  # Streamlit entrypoint (config, sidebar, routing)
├── app_pages/              # st.Page scripts (overview, map, emitters, per_capita, mix, climate, country)
├── co2_atlas/
│   ├── config.py           # Palette, typography, paths, and constants
│   ├── data.py             # CSV loading, filters, rankings, world shares, peaks
│   ├── figures.py          # Plotly charts and unified visual theme
│   ├── formatting.py       # Number formatting, units, and FR/EN country names
│   ├── i18n.py             # Bilingual FR/EN dictionary
│   ├── layout.py           # Injected CSS, sidebar, headers, KPI grids, footer
│   ├── versioning.py       # Version reader from VERSION
│   └── pages/              # Rendering logic for the 7 views
├── scripts/
│   ├── build_dataset.py    # Rebuilds lean dataset from the OWID CO2 master
│   ├── bump_version.py     # Semantic version bump (VERSION + CHANGELOG.md)
│   ├── make_logo.py        # Logo generator
│   └── qa_screenshot.py    # Automated visual QA check
├── powerbi/
│   ├── co2_dashboard.pbix  # Power BI report
│   └── data/               # Source CSV/XLSX tables for Power BI
├── data/                   # Versioned datasets (OWID CO2 & temperatures 1850-2025)
├── jupyternotebook/        # Exploratory data analysis notebook and PDF export
├── docs/                   # Screenshots (aperçu.png, overview.png)
├── static/fonts/           # Local fonts (Inter, Space Grotesk)
├── assets/                 # Application logo
├── tests/                  # pytest suite (data, figures, i18n, versioning, AppTest smoke)
├── .github/workflows/      # ci.yml (ruff + pytest + Docker), data-refresh.yml, version-bump.yml
├── CHANGELOG.md            # Version history (Keep a Changelog)
├── Dockerfile
├── pyproject.toml
├── README.md / README.fr.md
├── requirements.txt
└── VERSION
```

## Data Refresh

```bash
python scripts/build_dataset.py
```

The `.github/workflows/data-refresh.yml` GitHub Actions workflow automatically rebuilds `data/co2_owid_lean.csv` from *Our World in Data* every month (2nd of the month at 06:30 UTC), runs the non-regression test gate (`pytest -m "not control"`), bumps the minor version, and pushes a tag if the dataset changed.

## Quality & Tests

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```

- `tests/test_data.py`: dataset integrity, ISO-3 filtering, rank and world-share calculations.
- `tests/test_figures.py`: validation of generated Plotly figures.
- `tests/test_i18n.py`: strict FR/EN key parity and translation completeness.
- `tests/test_versioning.py`: `VERSION` / `CHANGELOG.md` consistency.
- `tests/test_app_smoke.py`: `AppTest` smoke tests for navigation, language switching, and all 7 pages.

## Power BI Twin

> Available in French only

![powerbi](docs/aperçu_powerbi.png)

Alongside the interactive Streamlit app, a Power BI report (`powerbi/co2_dashboard.pbix`) presents the same global emissions, energy mix, and annual temperature indicators using the tables in `powerbi/data/`:

| `powerbi/data/` file | Content |
| --- | --- |
| `owid_co2_latest_release.csv` | Full CO2 emissions series by country and fuel |
| `temperature_annual_1850_2025.csv` | Annual temperature anomalies and series 1850-2025 |
| `visualizing_global_CO2_emissions_data_dictionary.xlsx` | Variable dictionary and metadata |

## Author

Maxime NDACLEU - Data Analyst & BI

<p align="left">
  <a href="https://github.com/maxin-dac"><img src="https://img.shields.io/badge/GitHub-maxin--dac-181717?style=flat&logo=github&logoColor=white" alt="GitHub" /></a>
  <a href="https://www.linkedin.com/in/maximendacleu"><img src="https://img.shields.io/badge/LinkedIn-maximendacleu-0A66C2?style=flat&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
</p>

## License

MIT. Emissions series are sourced from *Our World in Data* / *Global Carbon Budget*; climate series are sourced from Met Office HadCRUT5, NOAA NCEI, and CRU-CY.
