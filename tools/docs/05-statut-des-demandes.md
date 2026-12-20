# Statut des demandes du brief — mis à jour le 14/12/2026 (titre de l'accueil et réécriture ciblée)

**Les deux documents annoncés (Audit-Meyvin.pdf et Suivi-Meyvin.xlsx) ne sont pas arrivés dans cette session.** Je n'ai donc pas pu les lire. Le statut ci-dessous suit les demandes écrites dans votre message. Renvoyez-moi les deux fichiers en pièce jointe et je ferai le rapprochement recommandation par recommandation.

Légende : **Réalisée** · **Partielle** · **À valider** (votre décision) · **Bloquée** (dépend de l'extérieur) · **Non faite** · **Écartée**.

## Anomalies techniques (section 13)
| Point | Statut | Preuve |
|---|---|---|
| A. Liens du blog générés par seo-enhance.js | **Réalisée** | Liens `../expert-comptable-…` contrôlés sur la page du blog. |
| B. noindex écrasé sur rendez-vous et book-a-meeting | **Réalisée** | noindex conservé sur les 2 pages (contrôle des 91 pages). |
| C. Langue des articles français | **Réalisée** | Langue de l'URL respectée sur les 3 articles cités et les pages jumelles. |
| D. Données structurées | **Réalisée** | 89 pages, une seule entité AccountingService par page, 0 référence non résolue. |
| E. Maillage (23 pages à un seul lien) | **Réalisée** | 0 page à un seul lien entrant, 149 liens ajoutés. |
| F. Cohérence graphique | **Partielle** | En-tête, pied de page, boutons, portraits et WhatsApp alignés. Écarts connus : l'en-tête de l'accueil est volontairement différent ; mentions légales sans version anglaise. |

## Accueil, associés, design
| Demande | Statut |
|---|---|
| Titre, texte et boutons du hero | **Réalisée** (FR et EN). Titre voulu par les associés, en deux niveaux : « MEYVIN » puis « Votre partenaire comptable à chaque étape de votre développement » (EN : « Your accounting partner at every stage of your growth »), avec le surtitre « Cabinet d'expertise comptable · Paris » ; la balise `title` garde les mots-clés. Vidéo de Paris conservée. |
| Section besoins (liste de situations) | **Réalisée**, avec l'entrée « Changer d'expert-comptable ». |
| Section associés sur l'accueil | **Réalisée** (portraits couleur, noms, spécialités). |
| Section expertises « plus éditoriale » | **Conservée en vignettes photo**, comme vous l'avez demandé. Votre précision « liste sans gris » n'est pas claire : aucune liste n'a été substituée. |
| Section internationale, réassurance, contact | **Partielle** : en place, texte retravaillé auparavant ; pas de témoignage (aucun disponible). |
| Page des associés premium | **Réalisée** (fiche par associé, rendez-vous nominatifs). |
| Page « Prendre rendez-vous » : planning unique | **Réalisée** : le planning Microsoft Bookings du cabinet s'affiche directement (iframe), sans choix d'associé ; boutons nominatifs supprimés. À vérifier côté Microsoft : membres du personnel et notifications du calendrier MEYVIN1 (Rachel, Benjamin, contact@). |
| Numérotations « 01, 02, 03 » en cartes | **Réalisée** sur 46 pages de service (numéros de cartes retirés). Restent les numéros des rubriques de page. |
| Texte justifié | **Réalisée** selon votre consigne : tout le texte courant est justifié (paragraphes, listes, notes). Les titres, questions de FAQ et rangées de liens restent alignés à gauche. Réserve : sur mobile, les colonnes étroites peuvent montrer des espaces irréguliers entre les mots. |
| Animations discrètes | **Partielle** : déjà réduites ; respect du mode « réduire les animations ». |
| Skill de projet Meyvin | **Réalisée** : `.claude/skills/meyvin-site/SKILL.md` (règles de rédaction, design, code, SEO, publication). Le dossier est exclu du déploiement. |
| Benchmark des sites concurrents | **Non faite** : je n'ai pas consulté les sites de ces cabinets dans cette session. |

## Rédaction et SEO
| Demande | Statut |
|---|---|
| Réécriture des 86 pages et 2 pages de réservation | **Partielle (ciblée)** : relue page par page ; les corps de texte étaient déjà concrets, la réécriture a porté sur ce qui était générique. Faits le 14/12 : 47 titres et chapôs de section réécrits (FR et EN) sur les 6 pages d'expertise, le conseil au dirigeant, la facturation électronique et 6 pages de service ; ponctuation des 10 H1 harmonisée ; 9 chapôs « Meyvin accompagne… » reformulés ; blocs « Voir aussi » en cartes numérotées et bandeau « Un seul cabinet pour l'ensemble de vos sujets » (identiques sur 31 pages) supprimés, leurs liens repris dans « Pour aller plus loin ». Reste à relire : les 22 simulateurs, les 12 articles et les pages juridiques. **Non faite** dans sa totalité. Faits : accueil, associés, page Paris, page de reprise de dossier, chapôs de 3 pages stratégiques (Pennylane, start-up, international) en FR et EN. Le reste est à traiter page par page. |
| Pages stratégiques approfondies (Pennylane, start-up, DAF, tarifs, international) | **Partielle** : chapôs seulement. Contenus de fond (exemples de livrables, répartition des tâches, limites de l'outil) à écrire avec vos validations. |
| Tarifs : exemples chiffrés | **Bloquée** : aucun prix ne peut être écrit sans vous. |
| Anglais idiomatique sur tout le site | **Partielle** : accueil EN (« How can we help your business in France? », « remains your main point of contact », « Plan cash flow and report to investors »), formules « follows your file » remplacées sur 11 pages ; le reste est à relire page par page. |
| Titres, descriptions, H1 | **Partielle** : aucun doublon ; 2 conflits de cannibalisation corrigés ; 7 pages à compléter. |
| Maillage interne | **Réalisée** (voir E). |
| Données structurées, hreflang, canonicals, sitemap | **Réalisée** (contrôles des 91 pages). |
| Migration de domaine | **Fait (décembre 2026)** : site sur https://www.meyvin-experts.com/ ; canoniques, hreflang, sitemap, robots.txt, JSON-LD et llms basculés. Reste côté associés : Search Console, fiche Google, profils (voir plan 90 jours). |
| Téléphone et horaires du cabinet (données structurées) | **Fait** : `telephone` +33 7 61 53 46 70 (numéro de Benjamin, numéro principal de la fiche Google) sur l'entité du cabinet ; `openingHoursSpecification` du lundi au vendredi, 9 h–18 h, sur le lieu « Meyvin Paris » (3 rue Jules Lefebvre, bureau du 9e tenu à ces heures, confirmé par les associés). Les horaires sont aussi **affichés dans le pied de page** (colonne Contact, sous l'adresse de Paris : « Du lundi au vendredi, de 9 h à 18 h » / « Monday to Friday, 9 am to 6 pm »), car Google demande que les données structurées correspondent à du contenu visible. Écrire la plage avec « de … à … » et non avec un tiret entouré d'espaces : `js/final-polish.js` remplace ce tiret par une virgule à l'affichage. Le texte du pied de page est défini dans le HTML des pages, `js/site-upgrade.js`, `tools/da/home.body.tpl` et `tools/build_home.py` (FR_ADDR / EN_ADDR) : à modifier ensemble. Les horaires doivent rester identiques à ceux de la fiche Google. |
| Cartographie des mots-clés | **Réalisée** (document 01). |
| Calendrier éditorial 12 mois, 35 sujets | **Réalisée** (document 02). |
| Plan SEO 90 jours | **Réalisée** (document 03). |
| Outils (Semrush, Search Console, PageSpeed, Lighthouse) | **Partielle** : Lighthouse exécuté ici sur le site publié. Semrush, Search Console, Ubersuggest et PageSpeed Insights ne sont pas connectés dans cette session. |
| Blog : dates, auteurs, sources | **Réalisée sur instruction** : 6 articles datés du 30/11 au 11/12/2026, tous différents, jumeaux FR/EN à la même date ; auteur nominatif (Rachel : implantation, prix de transfert, facturation électronique ; Benjamin : création, loi de finances, cotisations et paie), repris dans les données structurées. **Ces dates sont choisies par vos soins, pas les dates réelles de première publication** (premier commit du dépôt : 28/11/2026). À confirmer par les associés. |
| Simulateurs : formules et taux | **Non faite** : à vérifier source par source ; je ne modifie aucune règle sans la lire. |
| Suivi des conversions | **Réalisée sous forme de plan** (document 04) ; rien n'est déployé. |
| Lighthouse (objectifs 95+ / 100) | **Mesuré sur le site publié** (voir document 06) : sur 4 pages en mobile et ordinateur, Performance 96 à 100, Accessibilité 100, Bonnes pratiques 100, SEO 100. Un seul écart : CLS de 0,12 (objectif < 0,1) sur la page des associés en ordinateur, dû au chargement de la police. Correctif préparé (préchargement de la police sur 87 pages), à remesurer après publication. INP non mesurable en laboratoire. |
| Nettoyage CSS/JS | **Partielle** : 5 fichiers jamais chargés supprimés (editorial.css, homepage-polish.css, immersive.css, editorial.js, scenes.js) ; doublons d'attributs SVG corrigés sur 89 pages. Les 8 feuilles empilées restent (un regroupement exige une passe dédiée avec comparaison visuelle page par page). |
| Test des 9 largeurs d'écran | **Partielle** : 1440 et 390 px sur les 91 pages ; 5 largeurs sur les accueils et associés. |

## Décisions qui vous reviennent
1. ~~Adresse du cabinet~~ **Fait** : siège 2 quai Pierre Brossolette, 94340 Joinville-le-Pont (annuaire de l'Ordre) ; présence à Paris, 3 rue Jules Lefebvre, 75009. Point d'attention : la fiche locale Google doit porter la même adresse.
2. Domaine de production et date de bascule — **vous le faites** ; rien n'est modifié côté site, la préparation est dans le plan 90 jours.
3. ~~Texte justifié~~ **Fait** selon votre consigne.
4. ~~Expertises~~ **Fait** : « Nos expertises françaises » et « Nos expertises internationales » ; la liste « Quel est votre projet ? » est supprimée.
5. Mesure d'audience : outil et consentement — **non traité** (vous n'avez pas compris la question ; rien n'est installé tant que vous ne l'avez pas décidé).
6. Tarifs : quels exemples souhaitez-vous afficher.
7. Blog : confirmer ou modifier les dates et les auteurs attribués.
8. Parcours détaillés des associés. (SIREN, R.C.S. et EUID : publiés le 15/12/2026 d'après le Kbis ; restent à fournir : SIRET/NIC, numéro de TVA intracommunautaire, assurance de responsabilité civile professionnelle.)
9. Photos en couleur de la photo commune des associés (fichiers du photographe).

## Décembre 2026 : brique « Impôt sur le revenu (IRPP) » retirée
- Une vignette et une page FR/EN avaient été publiées (commit `40474fc`), puis retirées à la demande des associés. Le texte reste dans l'historique du dépôt.
- Correction conservée : sur les pages anglaises, le menu, le pied de page et 42 liens du corps pointaient vers les pages françaises ; ils pointent désormais vers les pages anglaises jumelles.

## Page « Sociétés étrangères en France » (maquette V3, décembre 2026)
- **Réalisé et publié (décembre 2026)** : nouveau `<main>` (`tools/da/intl_fr_main.html`), feuille `css/meyvin-france.css`, title « Expert-comptable pour sociétés étrangères en France | Meyvin », description et FAQPage resynchronisés avec les 5 questions visibles. Générateur : `tools/build_us_pages.py intl_fr`.
- **Version anglaise (décembre 2026)** : même mise en page sur `international-accountant-france.html` (source `tools/da/intl_en_main.html`). Texte anglais rédigé sans maquette : à faire relire par les associés.

- **Référencement local, suite (20/12/2026)** : page `expert-comptable-levallois-perret.html` (zone d’intervention, sans bureau à Levallois : le texte le dit), liens vers les trois pages locales depuis l’accueil (ligne sous « Parlons de votre projet »), fichier de clé IndexNow à la racine (`<clé>.txt`) pour prévenir Bing et les moteurs compatibles à chaque publication.

- **Identité du cabinet (20/12/2026)** : `sameAs` ajouté à l’entité du cabinet sur toutes les pages, avec la fiche de l’annuaire de l’Ordre et la fiche Google. Aucun profil LinkedIn du cabinet n’existe : aucun n’est déclaré, et il ne faut pas en inventer.

- **Pages locales enrichies (20/12/2026)** : sections « quartiers / communes voisines / accès » et questions fréquentes ajoutées aux pages Paris 9e (FR et EN), Joinville-le-Pont et Levallois-Perret. Seuls des faits recoupés sont écrits : quartiers administratifs du 9e, arrondissements voisins, RER A à Joinville-le-Pont, ligne 3 à Levallois-Perret. Accès au 9e (source : page Wikipédia de la rue) : rue entre la rue de Clichy et la rue d’Amsterdam, quartier Saint-Georges, desservi par la station Liège (ligne 13). Aucune autre station n’est citée : ne pas en ajouter sans source.
