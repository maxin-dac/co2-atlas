"""Internationalisation FR/EN — dictionnaire plat, clé unique par chaîne.

Usage : ``t("fr", "overview.title")``. Les clés manquantes lèvent une
erreur (les tests vérifient la parité fr/en et l'exhaustivité à l'exécution).

Ton éditorial : les textes s'adressent à un public de visiteurs, jamais à
l'analyste — pas de jargon interne, pas de référence au code ou au notebook,
pas d'adresse directe au lecteur.
"""
from __future__ import annotations

LANGS = ("fr", "en")
DEFAULT_LANG = "fr"

TR: dict[str, dict[str, str]] = {
    "fr": {
        # --- application / barre latérale ---
        "app.brand": "ATLAS CO2",
        "app.tagline": "Émissions mondiales et climat · 1750-{year}",
        "app.lang_label": "Langue",
        "app.dataset_label": "Sources",
        "app.source_co2": "Our World in Data · Global Carbon Budget {vintage}",
        "app.source_climate": "Climat : HadCRUT5 · NOAA NCEI · CRU-CY",
        "app.perimeter": "{n} pays et territoires · 1750-{year}",
        "app.version": "Version",
        "app.chip_countries": "{n} pays",
        "app.footer": (
            "Données : Our World in Data — Global Carbon Budget {vintage} · "
            "Climat : Met Office HadCRUT5, NOAA NCEI, CRU-CY · Code sous licence MIT"
        ),
        "nav.overview": "Accueil",
        "nav.map": "Carte mondiale",
        "nav.emitters": "Top émetteurs",
        "nav.per_capita": "Par habitant",
        "nav.mix": "Mix énergétique",
        "nav.climate": "Climat",
        "nav.country": "Analyse pays",
        "lang.fr": "Français",
        "lang.en": "English",

        # --- éléments communs ---
        "common.year": "Année",
        "common.country": "Pays",
        "common.top_n": "Nombre de pays affichés",
        "common.download": "Télécharger les données (CSV)",
        "common.read": "Lecture",
        "common.caveat": "Point de vigilance",
        "common.source": "Source",
        "common.world": "Monde",
        "common.mt": "Mt",
        "common.t": "t",
        "common.celsius": "°C",
        "common.empty": "Aucune donnée pour cette sélection.",

        # --- combustibles ---
        "fuel.coal": "Charbon",
        "fuel.oil": "Pétrole",
        "fuel.gas": "Gaz naturel",
        "fuel.cement": "Ciment",
        "fuel.flaring": "Torche et fuite",
        "fuel.other_industry": "Autre industrie",

        # --- axes de graphiques ---
        "axis.mt": "Millions de tonnes de CO2 (Mt)",
        "axis.t_per_capita": "Tonnes de CO2 par habitant",
        "axis.year": "Année",
        "axis.anomaly": "Anomalie de température (°C)",
        "axis.temperature": "Température (°C)",

        # --- Accueil ---
        "overview.eyebrow": "Historique mondial",
        "overview.title": "Deux siècles et demi d'émissions mondiales",
        "overview.sub": (
            "Émissions annuelles de CO2 fossile de 1750 à {year}, en millions de "
            "tonnes, avec leur décomposition par combustible."
        ),
        "overview.kpi_total": "Émissions mondiales {year}",
        "overview.kpi_percap": "Par habitant {year}",
        "overview.kpi_anomaly": "Anomalie thermique {year}",
        "overview.kpi_cumul": "Émis depuis 1750",
        "overview.kpi_total_sub": "CO2 fossile, hors usage des sols",
        "overview.kpi_percap_sub": "moyenne mondiale, transport international inclus",
        "overview.kpi_anomaly_sub": "HadCRUT5, réf. 1861-1890",
        "overview.kpi_cumul_sub": "convention OWID ; les rapports GCB comptent depuis 1850",
        "overview.fig_history": "Émissions mondiales de CO2 fossile",
        "overview.fig_fuels": "Émissions mondiales par combustible",
        "overview.ann_1850": "Révolution industrielle",
        "overview.ann_1932": "Grande Dépression",
        "overview.ann_1945": "Fin de la guerre",
        "overview.ann_1950": "Boom d'après-guerre",
        "overview.ann_1975": "Récession après le choc pétrolier de 1973",
        "overview.ann_1982": "Récession mondiale 1980–82",
        "overview.ann_1992": "Transition post-soviétique",
        "overview.ann_2009": "Crise financière mondiale",
        "overview.ann_2020": "Creux COVID-19",
        "overview.note_read": (
            "Les émissions mondiales restent modestes jusqu'au milieu du XXᵉ "
            "siècle, puis quadruplent en trois décennies avec l'essor du pétrole "
            "et du gaz. La progression ralentit depuis 2010, sans s'inverser : "
            "la dernière année couverte établit un nouveau record."
        ),
        "overview.note_scope": (
            "Les séries comptabilisent le CO2 de combustion fossile — charbon, "
            "pétrole, gaz — ainsi que le ciment et le torchage ; le changement "
            "d'usage des sols, qui en ajoute environ un dixième, n'est pas "
            "inclus. Le périmètre couvre les États et territoires documentés "
            "par la source, sans agrégats régionaux. Les indicateurs mondiaux "
            "suivent la ligne « Monde » de la source : elle inclut le transport "
            "aérien et maritime internationaux (≈ 3 % du total récent), qu'aucun "
            "pays ne porte dans ses comptes — additionner les seuls pays "
            "sous-estime donc le total mondial d'autant. Le cumul part de 1750, "
            "comme le graphique officiel OWID des émissions cumulées ; les "
            "rapports du Global Carbon Budget, eux, comptent depuis 1850 "
            "(≈ 4,6 Gt de moins)."
        ),

        # --- Carte mondiale ---
        "map.eyebrow": "Cartographie",
        "map.title": "Les émissions, pays par pays",
        "map.sub": (
            "Répartition des émissions de CO2 fossile pour l'année sélectionnée, "
            "en volume total ou rapportées à la population."
        ),
        "map.metric": "Mesure affichée",
        "map.metric_volume": "Total (Mt)",
        "map.metric_percap": "Par habitant (t)",
        "map.kpi_top_vol": "Premier émetteur {year}",
        "map.kpi_top_vol_sub": "{value} Mt de CO2 (seuil : 1 M d'habitants)",
        "map.kpi_top_pc": "Premier par habitant {year}",
        "map.kpi_top_pc_sub": "{value} t par habitant (seuil : 1 M d'habitants)",
        "map.kpi_countries": "Territoires cartographiés",
        "map.kpi_countries_sub": "données CO2 disponibles en {year}",
        "map.fig_title_vol": "Émissions totales — {year}",
        "map.fig_title_pc": "Émissions par habitant — {year}",
        "map.legend_vol": "Mt de CO2 (échelle √)",
        "map.legend_pc": "t de CO2 par habitant",
        "map.note_read": (
            "En volume, la carte est dominée par la Chine, les États-Unis et "
            "l'Inde ; rapportée à la population, elle fait ressortir les "
            "économies du Golfe, exportatrices d'hydrocarbures. La teinte suit "
            "la racine carrée des émissions : les pays qui en émettent peu "
            "restent volontairement proches du beige clair, très éloignés des "
            "plus gros émetteurs."
        ),
        "map.note_scope": (
            "Les territoires sans donnée pour l'année sélectionnée apparaissent "
            "en gris. Les montants cartographiés portent sur le CO2 fossile, "
            "hors changement d'usage des sols."
        ),

        # --- Top émetteurs ---
        "emitters.eyebrow": "Émissions par pays",
        "emitters.title": "Qui pèse le plus sur le budget carbone ?",
        "emitters.sub": (
            "Classement des pays par émissions totales pour l'année sélectionnée, "
            "et part du total mondial."
        ),
        "emitters.fig_title": "Top {n} émetteurs — {year}",
        "emitters.col_rank": "Rang",
        "emitters.col_country": "Pays",
        "emitters.col_total": "CO2 total (Mt)",
        "emitters.col_percap": "Par habitant (t)",
        "emitters.col_share": "Part du monde",
        "emitters.note_agg": (
            "Le classement se limite aux États et territoires : les ensembles "
            "régionaux (continents, unions économiques, groupes de revenus) en "
            "sont exclus. Chaque part du total mondial se lit donc sans double "
            "comptage."
        ),
        "emitters.note_luc": (
            "Ces montants couvrent le CO2 fossile. L'ajout du changement d'usage "
            "des sols — la déforestation en particulier — modifierait l'ordre de "
            "plusieurs pays, notamment en Amazonie et en Asie du Sud-Est."
        ),

        # --- Par habitant ---
        "per_capita.eyebrow": "Émissions par habitant",
        "per_capita.title": "Les plus gros émetteurs par habitant",
        "per_capita.sub": (
            "Émissions rapportées à la population, année sélectionnée. Le seuil "
            "d'un million d'habitants neutralise les micro-États."
        ),
        "per_capita.pop_filter": "Limiter aux pays d'au moins 1 M d'habitants",
        "per_capita.fig_title": "Top {n} par habitant — {year}",
        "per_capita.col_rank_pc": "Rang / hab.",
        "per_capita.col_country": "Pays",
        "per_capita.col_pc": "t CO2 par habitant",
        "per_capita.col_rank_total": "Rang / volume",
        "per_capita.col_total": "CO2 total (Mt)",
        "per_capita.note_rule": (
            "Classement par volume et classement par habitant racontent deux "
            "histoires différentes : la Chine et les États-Unis dominent le "
            "premier, tandis que des économies de taille modeste fortement "
            "dépendantes des hydrocarbures — Qatar, Koweït, Émirats — dominent "
            "le second."
        ),
        "per_capita.note_threshold": (
            "Le seuil d'un million d'habitants écarte les micro-États, dont les "
            "émissions par habitant reflètent des infrastructures locales — "
            "raffineries, aviation, tourisme — plutôt qu'un mode de vie "
            "représentatif."
        ),

        # --- Mix énergétique ---
        "mix.eyebrow": "Décomposition par combustible",
        "mix.title": "La décomposition par combustible",
        "mix.sub": (
            "Six sources d'émissions : charbon, pétrole, gaz, ciment, torchage "
            "et autre industrie, pour le pays sélectionné."
        ),
        "mix.country": "Pays",
        "mix.period": "Période affichée",
        "mix.show_luc": "Superposer la trajectoire incluant l'usage des sols (LUC)",
        "mix.fig_title": "Mix énergétique — {country}",
        "mix.luc_label": "CO2 incluant LUC",
        "mix.identity_title": "Méthodologie",
        "mix.identity_ok": (
            "La somme des six sources reconstitue le total publié : écart "
            "médian de {gap} % sur la série, hors exceptions historiques "
            "documentées."
        ),
        "mix.note_kuwait": (
            "Koweït, 1991 : les feux des puits de pétrole consécutifs à la "
            "guerre du Golfe sont comptabilisés à part par la source, ce qui "
            "sous-estime alors la décomposition par combustible."
        ),
        "mix.note_nulls": (
            "La catégorie « autre industrie » n'est pas documentée pour tous "
            "les pays et toutes les années ; les périodes sans donnée sont "
            "traitées comme nulles dans la décomposition."
        ),

        # --- Climat ---
        "climate.eyebrow": "Températures mondiales",
        "climate.title": "Le thermomètre du monde",
        "climate.sub": (
            "Anomalies de température mondiales selon trois jeux de référence, "
            "et température absolue estimée par NOAA."
        ),
        "climate.kpi_anomaly": "Anomalie {year} (HadCRUT5, réf. 1861-1890)",
        "climate.kpi_anomaly_sub": "série rebasée 1861-1890",
        "climate.kpi_absolute": "Température absolue {year} (est. NOAA)",
        "climate.kpi_absolute_sub": "base 13,9 °C + anomalie NOAA",
        "climate.kpi_since_1900": "Réchauffement depuis 1900",
        "climate.kpi_since_sub": "anomalie {year} − anomalie 1900",
        "climate.fig_anomalies": "Anomalies mondiales, 1850-{year}",
        "climate.fig_absolute": "Température absolue estimée (NOAA)",
        "climate.band_label": "Incertitude 95 % (HadCRUT5 rebasée)",
        "climate.ref_label": "Moyenne 1901-2000 (13,9 °C)",
        "climate.legend_rebased": "HadCRUT5 (réf. 1861-1890)",
        "climate.legend_1990": "HadCRUT5 (réf. 1961-1990)",
        "climate.legend_noaa": "NOAA (réf. 1901-2000)",
        "climate.note_baseline": (
            "Trois références décrivent le même réchauffement : HadCRUT5 "
            "rapportée à 1861-1890, HadCRUT5 rapportée à 1961-1990 et NOAA "
            "rapportée à 1901-2000. Les courbes se comparent en tendance au "
            "sein d'une même série ; leurs niveaux ne sont pas interchangeables "
            "d'un jeu à l'autre."
        ),
        "climate.note_absolute": (
            "La température absolue est une reconstruction : moyenne mondiale "
            "1901-2000 estimée à 13,9 °C par la NOAA, à laquelle s'ajoute "
            "l'anomalie annuelle. Les températures nationales de la page "
            "Analyse pays ne couvrent que les surfaces terrestres."
        ),

        # --- Analyse pays ---
        "country.eyebrow": "Comparateur",
        "country.title": "Fiche et comparaison de pays",
        "country.sub": (
            "Trajectoires d'émissions, indicateurs {year}, rangs mondiaux et "
            "température locale absolue."
        ),
        "country.select": "Pays comparés",
        "country.fig_traj": "Émissions de CO2 par pays",
        "country.fig_temp": "Température absolue annuelle (CRU-CY, terres)",
        "country.kpi_total": "CO2 {year}",
        "country.kpi_percap": "Par habitant",
        "country.kpi_share": "Part mondiale {year}",
        "country.kpi_share_sub": "des émissions mondiales",
        "country.kpi_rank": "Rang / volume",
        "country.kpi_rank_pc": "Rang / habitant",
        "country.kpi_peak_value": "Pic historique",
        "country.kpi_peak_value_sub": "record depuis 1750",
        "country.kpi_peak": "Année du pic",
        "country.col_country": "Pays",
        "country.col_total": "CO2 {year} (Mt)",
        "country.col_percap": "Par hab. (t)",
        "country.col_share": "Part monde",
        "country.col_rank": "Rang / vol.",
        "country.col_rank_pc": "Rang / hab.",
        "country.col_peak_mt": "Pic (Mt)",
        "country.col_peak": "Année du pic",
        "country.note_ranks": (
            "Rangs établis parmi les pays de plus d'un million d'habitants en "
            "{year} : les micro-États n'affectent ni le classement par volume, "
            "ni celui par habitant."
        ),
        "country.note_cru": (
            "Températures nationales issues du jeu CRU de l'université d'East "
            "Anglia : moyennes annuelles sur les terres uniquement, disponibles "
            "pour environ 200 pays depuis 1901. Certains territoires — Taïwan, "
            "Mayotte — sont absents de cette source."
        ),
    },
    "en": {
        # --- application / sidebar ---
        "app.brand": "CO2 ATLAS",
        "app.tagline": "Global emissions and climate · 1750-{year}",
        "app.lang_label": "Language",
        "app.dataset_label": "Sources",
        "app.source_co2": "Our World in Data · Global Carbon Budget {vintage}",
        "app.source_climate": "Climate: HadCRUT5 · NOAA NCEI · CRU-CY",
        "app.perimeter": "{n} countries and territories · 1750-{year}",
        "app.version": "Version",
        "app.chip_countries": "{n} countries",
        "app.footer": (
            "Data: Our World in Data — Global Carbon Budget {vintage} · Climate: Met "
            "Office HadCRUT5, NOAA NCEI, CRU-CY · Code under the MIT license"
        ),
        "nav.overview": "Home",
        "nav.map": "World map",
        "nav.emitters": "Top emitters",
        "nav.per_capita": "Per capita",
        "nav.mix": "Energy mix",
        "nav.climate": "Climate",
        "nav.country": "Country focus",
        "lang.fr": "Français",
        "lang.en": "English",

        # --- common ---
        "common.year": "Year",
        "common.country": "Country",
        "common.top_n": "Number of countries shown",
        "common.download": "Download data (CSV)",
        "common.read": "Reading",
        "common.caveat": "Caveat",
        "common.source": "Source",
        "common.world": "World",
        "common.mt": "Mt",
        "common.t": "t",
        "common.celsius": "°C",
        "common.empty": "No data for this selection.",

        # --- fuels ---
        "fuel.coal": "Coal",
        "fuel.oil": "Oil",
        "fuel.gas": "Natural gas",
        "fuel.cement": "Cement",
        "fuel.flaring": "Flaring and leak",
        "fuel.other_industry": "Other industry",

        # --- chart axes ---
        "axis.mt": "Million tonnes of CO2 (Mt)",
        "axis.t_per_capita": "Tonnes of CO2 per capita",
        "axis.year": "Year",
        "axis.anomaly": "Temperature anomaly (°C)",
        "axis.temperature": "Temperature (°C)",

        # --- Home ---
        "overview.eyebrow": "Global history",
        "overview.title": "Two and a half centuries of global emissions",
        "overview.sub": (
            "Annual fossil CO2 emissions from 1750 to {year}, in million tonnes, "
            "with their fuel breakdown."
        ),
        "overview.kpi_total": "Global emissions {year}",
        "overview.kpi_percap": "Per capita {year}",
        "overview.kpi_anomaly": "Temperature anomaly {year}",
        "overview.kpi_cumul": "Emitted since 1750",
        "overview.kpi_total_sub": "fossil CO2, excl. land use",
        "overview.kpi_percap_sub": "world average, intl. transport included",
        "overview.kpi_anomaly_sub": "HadCRUT5, ref. 1861-1890",
        "overview.kpi_cumul_sub": "OWID convention; GCB reports count from 1850",
        "overview.fig_history": "Global fossil CO2 emissions",
        "overview.fig_fuels": "Global emissions by fuel",
        "overview.ann_1850": "Industrial revolution",
        "overview.ann_1932": "Great Depression",
        "overview.ann_1945": "End of WWII",
        "overview.ann_1950": "Post-war boom",
        "overview.ann_1975": "1973 oil crisis recession",
        "overview.ann_1982": "1980–82 global recession",
        "overview.ann_1992": "Post-Soviet transition",
        "overview.ann_2009": "Global financial crisis",
        "overview.ann_2020": "COVID-19 dip",
        "overview.note_read": (
            "Global emissions stayed modest until the mid-20th century, then "
            "quadrupled within three decades as oil and gas took over. Growth "
            "has slowed since 2010 without reversing: the latest year covered "
            "sets a new record."
        ),
        "overview.note_scope": (
            "The series account for fossil combustion CO2 — coal, oil, gas — "
            "plus cement and flaring; land-use change, which adds roughly a "
            "tenth, is not included. The perimeter covers the states and "
            "territories documented by the source, with no regional aggregates. "
            "Global indicators follow the source's own 'World' series: it "
            "includes international aviation and shipping (≈ 3% of recent "
            "totals), which no country carries in its own accounts — summing "
            "countries alone therefore falls short of the world total by that "
            "much. The cumulative total starts in 1750, matching OWID's "
            "official cumulative chart; Global Carbon Budget reports, by "
            "contrast, count from 1850 (≈ 4.6 Gt less)."
        ),

        # --- World map ---
        "map.eyebrow": "Mapping",
        "map.title": "Emissions, country by country",
        "map.sub": (
            "Where fossil CO2 emissions occur for the selected year, either as "
            "total volume or relative to population."
        ),
        "map.metric": "Displayed metric",
        "map.metric_volume": "Total (Mt)",
        "map.metric_percap": "Per capita (t)",
        "map.kpi_top_vol": "Largest emitter {year}",
        "map.kpi_top_vol_sub": "{value} Mt of CO2 (1M+ population)",
        "map.kpi_top_pc": "Highest per capita {year}",
        "map.kpi_top_pc_sub": "{value} t per person (1M+ population)",
        "map.kpi_countries": "Mapped territories",
        "map.kpi_countries_sub": "CO2 data available in {year}",
        "map.fig_title_vol": "Total emissions — {year}",
        "map.fig_title_pc": "Emissions per capita — {year}",
        "map.legend_vol": "Mt of CO2 (√ scale)",
        "map.legend_pc": "t of CO2 per capita",
        "map.note_read": (
            "By volume, the map is dominated by China, the United States and "
            "India; relative to population, it highlights the oil-exporting "
            "Gulf economies. Colour depth follows the square root of "
            "emissions: low-emitting countries deliberately stay close to "
            "pale beige, visually far from the largest emitters."
        ),
        "map.note_scope": (
            "Territories without data for the selected year appear in grey. "
            "Mapped amounts cover fossil CO2, excluding land-use change."
        ),

        # --- Top emitters ---
        "emitters.eyebrow": "Country emissions",
        "emitters.title": "Who weighs most on the carbon budget?",
        "emitters.sub": (
            "Countries ranked by total emissions for the selected year, with "
            "their share of the world total."
        ),
        "emitters.fig_title": "Top {n} emitters — {year}",
        "emitters.col_rank": "Rank",
        "emitters.col_country": "Country",
        "emitters.col_total": "Total CO2 (Mt)",
        "emitters.col_percap": "Per capita (t)",
        "emitters.col_share": "Share of world",
        "emitters.note_agg": (
            "The ranking only covers states and territories: regional groupings "
            "(continents, economic unions, income groups) are excluded. Each "
            "share of the world total can therefore be read without double "
            "counting."
        ),
        "emitters.note_luc": (
            "These amounts cover fossil CO2. Adding land-use change — "
            "deforestation in particular — would reorder several countries, "
            "notably in the Amazon and Southeast Asia."
        ),

        # --- Per capita ---
        "per_capita.eyebrow": "Per-capita emissions",
        "per_capita.title": "The largest per-capita emitters",
        "per_capita.sub": (
            "Emissions relative to population for the selected year. The "
            "one-million-inhabitant threshold neutralizes micro-states."
        ),
        "per_capita.pop_filter": "Limit to countries with at least 1M inhabitants",
        "per_capita.fig_title": "Top {n} per capita — {year}",
        "per_capita.col_rank_pc": "Rank / per cap.",
        "per_capita.col_country": "Country",
        "per_capita.col_pc": "t CO2 per capita",
        "per_capita.col_rank_total": "Rank / volume",
        "per_capita.col_total": "Total CO2 (Mt)",
        "per_capita.note_rule": (
            "Volume rankings and per-capita rankings tell two different stories: "
            "China and the United States dominate the former, while small, "
            "hydrocarbon-dependent economies — Qatar, Kuwait, the Emirates — "
            "dominate the latter."
        ),
        "per_capita.note_threshold": (
            "The one-million-inhabitant threshold rules out micro-states, whose "
            "per-capita figures reflect local infrastructure — refineries, "
            "aviation, tourism — rather than a representative way of life."
        ),

        # --- Energy mix ---
        "mix.eyebrow": "Fuel breakdown",
        "mix.title": "The fuel breakdown",
        "mix.sub": (
            "Six emission sources: coal, oil, gas, cement, flaring and other "
            "industry, for the selected country."
        ),
        "mix.country": "Country",
        "mix.period": "Displayed period",
        "mix.show_luc": "Overlay the land-use-inclusive trajectory (LUC)",
        "mix.fig_title": "Energy mix — {country}",
        "mix.luc_label": "CO2 including LUC",
        "mix.identity_title": "Methodology",
        "mix.identity_ok": (
            "The sum of the six sources matches the published total: median "
            "gap of {gap} % over the series, excluding documented historical "
            "exceptions."
        ),
        "mix.note_kuwait": (
            "Kuwait, 1991: the oil-well fires that followed the Gulf War are "
            "accounted for separately by the source, which understates the "
            "fuel breakdown for that year."
        ),
        "mix.note_nulls": (
            "The 'other industry' category is not documented for every country "
            "and year; periods without data are treated as zero in the "
            "breakdown."
        ),

        # --- Climate ---
        "climate.eyebrow": "Global temperatures",
        "climate.title": "The world's thermometer",
        "climate.sub": (
            "Global temperature anomalies from three reference datasets, and "
            "the NOAA-estimated absolute temperature."
        ),
        "climate.kpi_anomaly": "Anomaly {year} (HadCRUT5, ref. 1861-1890)",
        "climate.kpi_anomaly_sub": "rebased series, ref. 1861-1890",
        "climate.kpi_absolute": "Absolute temperature {year} (NOAA est.)",
        "climate.kpi_absolute_sub": "13.9 °C base + NOAA anomaly",
        "climate.kpi_since_1900": "Warming since 1900",
        "climate.kpi_since_sub": "{year} anomaly − 1900 anomaly",
        "climate.fig_anomalies": "Global anomalies, 1850-{year}",
        "climate.fig_absolute": "Estimated absolute temperature (NOAA)",
        "climate.band_label": "95% uncertainty (rebased HadCRUT5)",
        "climate.ref_label": "1901-2000 average (13.9 °C)",
        "climate.legend_rebased": "HadCRUT5 (ref. 1861-1890)",
        "climate.legend_1990": "HadCRUT5 (ref. 1961-1990)",
        "climate.legend_noaa": "NOAA (ref. 1901-2000)",
        "climate.note_baseline": (
            "Three baselines describe the same warming: HadCRUT5 against "
            "1861-1890, HadCRUT5 against 1961-1990, and NOAA against "
            "1901-2000. Curves compare in trend within a single series; their "
            "levels are not interchangeable across datasets."
        ),
        "climate.note_absolute": (
            "The absolute temperature is a reconstruction: the world average "
            "for 1901-2000, estimated at 13.9 °C by NOAA, plus the annual "
            "anomaly. Country temperatures on the Country focus page cover "
            "land surfaces only."
        ),

        # --- Country focus ---
        "country.eyebrow": "Comparison tool",
        "country.title": "Country sheet and comparison",
        "country.sub": (
            "Emission trajectories, {year} indicators, world ranks and absolute "
            "local temperature."
        ),
        "country.select": "Compared countries",
        "country.fig_traj": "CO2 emissions by country",
        "country.fig_temp": "Absolute annual temperature (CRU-CY, land)",
        "country.kpi_total": "CO2 {year}",
        "country.kpi_percap": "Per capita",
        "country.kpi_share": "World share {year}",
        "country.kpi_share_sub": "of global emissions",
        "country.kpi_rank": "Rank / volume",
        "country.kpi_rank_pc": "Rank / per capita",
        "country.kpi_peak_value": "Historical peak",
        "country.kpi_peak_value_sub": "record since 1750",
        "country.kpi_peak": "Peak year",
        "country.col_country": "Country",
        "country.col_total": "CO2 {year} (Mt)",
        "country.col_percap": "Per cap. (t)",
        "country.col_share": "World share",
        "country.col_rank": "Rank / vol.",
        "country.col_rank_pc": "Rank / per cap.",
        "country.col_peak_mt": "Peak (Mt)",
        "country.col_peak": "Peak year",
        "country.note_ranks": (
            "Ranks computed over countries with more than one million "
            "inhabitants in {year}: micro-states affect neither the volume "
            "rankings nor the per-capita ones."
        ),
        "country.note_cru": (
            "Country temperatures come from the CRU dataset of the University "
            "of East Anglia: annual land-only averages, available for about "
            "200 countries since 1901. Some territories — Taiwan, Mayotte — "
            "are absent from this source."
        ),
    },
}


def t(lang: str, key: str, **kwargs: object) -> str:
    """Retourne la chaîne traduite ; substitue ``{placeholders}`` si fournis."""
    if lang not in TR:
        raise KeyError(f"langue inconnue : {lang}")
    try:
        text = TR[lang][key]
    except KeyError as exc:
        raise KeyError(f"clé i18n absente ({lang}) : {key}") from exc
    if kwargs:
        text = text.format(**kwargs)
    return text
