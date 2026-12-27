# Changelog

Journal des versions de l'application Atlas CO2. Conventions du projet :
rafraîchissement des données = **minor**, chaque push sur `main` = **patch**,
rupture de compatibilité = **major** (manuelle). La version courante vit dans
le fichier [`VERSION`](VERSION) ; les incrémentations sont automatisées par
les workflows GitHub Actions `data-refresh.yml` et `version-bump.yml`.

## [1.4.3] — 2026-12-27
- Merge branch 'main' of https://github.com/maxin-dac/co2-atlas

## [1.4.2] — 2026-12-14
- Merge branch 'main' of https://github.com/maxin-dac/co2-atlas

## [1.4.1] — 2026-12-14
- Merge branch 'main' of https://github.com/maxin-dac/co2-atlas

## [1.4.0] — 2026-12-03
- Rafraîchissement des données : jeu OWID CO2 reconstruit depuis le master

## [1.3.7] — 2026-12-02
- Merge branch 'main' of https://github.com/maxin-dac/co2-atlas

## [1.3.6] — 2026-12-02
- Merge branch 'main' of https://github.com/maxin-dac/co2-atlas

## [1.3.5] — 2026-12-01
- Merge branch 'main' of https://github.com/maxin-dac/co2-atlas

## [1.3.4] — 2026-11-30
- feat: add GitHub Actions workflow for automated version bumping and releases

## [1.3.3] — 2026-11-30
- fix: update binary assets for improved visuals in documentation

## [1.3.2] — 2026-11-30
- Merge branch 'main' of https://github.com/maxin-dac/co2-atlas

## [1.3.1] — 2026-11-29
- fix: remove unnecessary blank lines in multiple scripts for cleaner code

## [1.3.0] — 2026-11-29
- Fiche pays : 7 indicateurs — part mondiale des émissions (%) et pic historique en Mt ajoutés aux cinq existants (rangées 4 + 3) ; tableau comparatif et export CSV enrichis ; dossier powerbi/ dédié au dashboard Power BI avec guide de branchement des sources.

## [1.2.3] — 2026-11-28
- Vue d'ensemble : conventions explicites — le par habitant et le cumul suivent la ligne « Monde » OWID (transport aérien/maritime internationaux inclus, ≈ 3 %) et le cumul part de 1750 (les rapports GCB comptent depuis 1850, ≈ 4,6 Gt de moins). Facilite la réconciliation avec d'autres tableaux de bord.

## [1.2.2] — 2026-11-28
- Carte mondiale : échelle racine carrée à la place du logarithme — les petits émetteurs redeviennent visuellement très éloignés des plus gros (Chine seule au maximum), dégradé rééquilibré et graduations 100/1 000/3 000/10 000.

## [1.2.1] — 2026-11-28
- Fonds noirs neutres restaurés (retour au thème d'origine) : le brun ne touche plus que les accents — boutons, menus, logo, séries de graphiques et carte.

## [1.2.0] — 2026-11-28
- Identité visuelle « terre » : palette brune (boutons, menus, logo, graphiques) et échelle de carte corrigée — du beige pâle (faibles émissions) au brun profond (Chine) ; USA/Russie vérifiés au pixel.

## [1.1.0] — 2026-11-28
- Refonte « site web public » : navigation à icônes en barre latérale (st.navigation, pages fichiers), bannière d'accueil, cartes pour graphiques et tableaux.
- Nouvelle page Carte mondiale : choroplèthe volume/habitant, échelle logarithmique, projection natural earth.
- Typographie auto-hébergée : Space Grotesk (titres) + Inter (texte), servies depuis static/fonts.
- Noms de pays courants traduits en français (Chine, États-Unis...), libellés de navigation sans numérotation.
- Réécriture éditoriale des encadrés Lecture / Point de vigilance / Source (ton public, sans jargon interne).

## [1.0.0] — 2026-11-28
- Version initiale : application Streamlit bilingue FR/EN (6 questions d'analyse), jeu OWID embarqué (Global Carbon Budget 2026, 1750-2025), CI GitHub Actions, image Docker, tests pytest.
