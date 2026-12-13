# Mesures Lighthouse — site publié, 13/12/2026

Outil : Lighthouse 12, Chromium headless exécuté dans ma session, contre https://benjamincpa94.github.io/rb-partners-site/ (version publiée de `main` avant cette refonte). Mesures de laboratoire, une seule exécution par page : l'écart d'une exécution à l'autre peut atteindre quelques points. L'INP est une mesure de terrain : elle n'est pas disponible ici. Les objectifs de votre brief sont rappelés en tête de tableau.

| Page | Appareil | Perf. | Access. | Bonnes prat. | SEO | LCP (s) | CLS | TBT (ms) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| *Objectif du brief* | | *95+* | *95+* | *100* | *100* | *< 2,5* | *< 0,1* | |
| Accueil | mobile | 100 | 100 | 100 | 100 | 1,35 | 0,000 | 81 |
| Accueil | ordinateur | 100 | 100 | 100 | 100 | 0,39 | 0,000 | 0 |
| Expert-comptable à Paris | mobile | 100 | 100 | 100 | 100 | 1,35 | 0,002 | 0 |
| Expert-comptable à Paris | ordinateur | 100 | 100 | 100 | 100 | 0,40 | 0,000 | 0 |
| Les associés | mobile | 99 | 100 | 100 | 100 | 1,85 | 0,000 | 0 |
| Les associés | ordinateur | 96 | 100 | 100 | 100 | 0,38 | **0,120** | 0 |
| Accueil EN | mobile | 100 | 100 | 100 | 100 | 1,54 | 0,000 | 37 |
| Accueil EN | ordinateur | 100 | 100 | 100 | 100 | 0,35 | 0,000 | 0 |

## Lecture
- Toutes les mesures atteignent les objectifs, sauf le CLS de la page des associés en ordinateur (0,12 au lieu de moins de 0,1).
- **Cause :** le portrait de Rachel se décale quand la police DM Sans finit de charger (Lighthouse l'indique : « Web font loaded »). Mes propres mesures dans Chromium ne reproduisent presque pas ce décalage (0,001) : il apparaît avec la connexion ralentie simulée par Lighthouse.
- **Correctif préparé sur la branche :** préchargement de la police sur 87 pages (déjà en place sur les deux accueils). À remesurer après publication.
- **Non mesuré :** pages de simulateurs, blog et autres pages de service ; Lighthouse sur la branche (non publiée) ; INP.
