---
name: meyvin-site
description: Règles de rédaction, de design, de référencement et de publication du site Meyvin (cabinet d'expertise comptable à Paris, GitHub Pages, pages FR/EN). À charger avant toute modification de texte, de mise en page, de métadonnées ou de déploiement dans ce dépôt.
---

# Site Meyvin : règles du projet

## Qui est Meyvin
- Cabinet d'expertise comptable indépendant à Paris, fondé par **Rachel Illouz** (sociétés étrangères et groupes internationaux, implantation en France) et **Benjamin Haziza** (entrepreneurs et dirigeants en France : TPE, PME, start-up, professions libérales).
- Atout principal : le visiteur échange directement avec l'associé qui suit son dossier.
- Les missions américaines ne sont **pas** assurées par Meyvin : elles sont confiées à un partenaire titulaire du diplôme américain de CPA. Ne jamais attribuer ce titre à Rachel, à Benjamin ou au cabinet. Ne jamais dire que le cabinet est commissaire aux comptes.
- Adresses : siège (Ordre) 2 quai Pierre Brossolette, 94340 Joinville-le-Pont. Présence à Paris : 3 rue Jules Lefebvre, 75009. Les deux apparaissent dans le pied de page, les données structurées, les mentions légales et la page des associés.

## Ce qu'on n'invente jamais
Témoignages, avis, clients, chiffres commerciaux, tarifs et honoraires, diplômes, certifications, distinctions, références, photos d'équipe fabriquées. Pas de générateur d'image. Ne pas toucher aux visages ni aux portraits des associés. Si une information manque, la signaler dans `tools/docs/05-statut-des-demandes.md` au lieu de la deviner.

## Ton et rédaction
- Un expert-comptable qui explique son travail à un dirigeant : phrases courtes, précises, naturelles. Un exemple concret vaut mieux qu'un adjectif.
- Éviter le mot « client » pour décrire la relation avec le cabinet (préférer « dirigeants », « entreprises », « vous »).
- À ne pas écrire : accompagnement sur mesure, partenaire de confiance, partenaire de votre réussite, approche personnalisée, au cœur de vos enjeux, solutions innovantes, expertise reconnue, bien plus qu'un expert-comptable, à chaque étape de votre croissance, libérez votre potentiel, concentrez-vous sur l'essentiel, naviguer dans la complexité, solutions adaptées à vos besoins, « que vous soyez d'ici ou d'ailleurs », « pôle franco-franco ».
- Exception voulue par les associés : le mot « 360° » dans le titre de la carte franco-américaine de la section internationale de l'accueil. La liste « Quel est votre projet ? » a été supprimée de l'accueil (doublon avec les expertises) ; « Changer d'expert-comptable » est repris par la ligne placée sous les vignettes d'expertise.
- Exception voulue par les associés : le titre de l'accueil, en deux niveaux sans virgule ni barre bleue : « MEYVIN » en grand puis « Votre partenaire comptable à chaque étape de votre développement » (EN : « Your accounting partner at every stage of your growth »). Le sous-titre est sur deux lignes (saut avant « de votre développement », masqué sur mobile) et l'accroche a la même largeur que la première ligne (`.hero__text` en `fit-content`). L'accroche donne Paris 9e, le siège à Joinville-le-Pont, les publics (dirigeants, indépendants, PME, start-up) et l'accompagnement international, sans attribuer un public à un associé : volonté des associés, pour ne pas laisser croire que l'un des deux est moins sollicité. Le `h1` reste unique (`.hero__brand` + `.hero__tag`). Le `<title>` et le surtitre gardent « cabinet d'expertise comptable à Paris » pour le référencement. Ne pas reprendre ces formules ailleurs.
- Typographie française : espace insécable avant `? : ; !` et dans les nombres ; guillemets « » ; apostrophe typographique. Lancer `python3 tools/frtypo.py` après toute génération.
- Anglais : idiomatique, pas de calque. « Remains your main point of contact », pas « follows your file ».

## Design
- Identité conservée : logo et monogramme M, bleu marine `#102b57`, bleu accent `#2856d8`, bleu clair `#c5dcff`, blanc, polices du site, portraits des associés. Pas de nouvelle teinte.
- Éviter : cartes toutes identiques, pictogrammes génériques, dégradés, effets lumineux, badges décoratifs, numéros 01/02/03, animations systématiques, photos de banque d'images qui ne servent qu'à meubler.
- Le texte courant est **justifié** (voulu par les associés) : le script `js/da-layout.js` ajoute la classe `is-justify`. Les titres, les questions de FAQ et les rangées de liens restent alignés à gauche.
- Animations discrètes, désactivées si `prefers-reduced-motion`.

## Organisation du code
- Pages statiques FR/EN jumelles (hreflang). L'accueil (`index.html`, `french-accountant-paris.html`) et la page des associés sont **générés** : modifier `tools/build_home.py`, `tools/da/home.body.tpl`, `tools/da/home.css`, `tools/build_associes_main.py`, jamais les HTML à la main.
- Après une génération : `python3 tools/add_photos.py`, `python3 tools/frtypo.py`, `python3 tools/a11y_svg.py`, `python3 tools/build_assets.py` (assemble `css/site.css`, nouveau `?v=`), `python3 tools/build_llms_full.py`.
- Les pages de service portent un bloc `window.RB_SEO_PAGE` dont le texte est appliqué au chargement : garder ce bloc et le HTML statique synchronisés.
- **Page « Sociétés étrangères en France » (`expert-comptable-international.html`, maquette V3)** : son `<main>` vient de `tools/da/intl_fr_main.html` et ses styles de `css/meyvin-france.css` (chargé après `css/site.css`, sur cette page seulement). Le jumeau anglais (`international-accountant-france.html`) a la même mise en page : source `tools/da/intl_en_main.html`, même feuille de style. Régénérer avec `python3 tools/build_us_pages.py intl_fr` ou `intl_en` (une clé = une page) puis la chaîne ci-dessus. Sans argument, le script reconstruit les 6 pages US/International, dont 5 ont reçu des retouches après génération : ne pas le lancer sans argument. Le JSON-LD FAQPage de cette page est lu dans les `<details>` visibles. `data-da-layout="custom"` sur le `<main>` et la classe `page-photo` sur l'image de Paris empêchent `js/da-layout.js` d'ajouter sommaire, bandeau de tours ou numéro de téléphone.
- Le dossier `tools/` n'est pas publié. Le dossier `.claude/` non plus (exclu du déploiement).

## Référencement
- Une page = un titre, une description, un H1 uniques. Canonique, hreflang réciproque FR/EN, `x-default`.
- Conserver les URL existantes. Le site est publié sur **https://www.meyvin-experts.com/** (GitHub Pages, domaine personnalisé, décembre 2026) : `meyvin-experts.com`, `http://` et l'ancienne adresse `benjamincpa94.github.io/rb-partners-site/` redirigent en 301. Toutes les adresses absolues (canonique, hreflang, Open Graph, JSON-LD, sitemap, robots.txt, llms) partent de cette base, définie par `BASE` dans les générateurs `tools/build_*.py`. Aucune modification du DNS ni de la messagerie sans accord des associés (le domaine est à leur main chez OVH).
- Données structurées : une entité `AccountingService` (`#organization`) + les deux `Person`, reprises sur toutes les pages ; `BlogPosting` sur les articles avec date et auteur.
- Plan de mots-clés, calendrier éditorial et plan 90 jours : `tools/docs/01` à `03`.

## Vérifier avant de proposer la mise en ligne
1. Rendu des 91 pages en 1440 et 390 px : 0 erreur JS, 0 débordement, 0 image cassée.
2. Liens internes, ancres, réciprocité FR/EN.
3. Données structurées valides.
4. Liens de rendez-vous nominatifs de Rachel et de Benjamin ouverts sur le bon calendrier.
5. Page de rendez-vous : un seul planning (page Microsoft Bookings du calendrier MEYVIN1, constante `SHARED` de `tools/build_booking_page.py`) affiché dans un iframe, sans choix d'associé ni question sur le sujet : Rachel ou Benjamin prend le rendez-vous selon le projet. Tous les boutons du site (`data-booking`) mènent à cette page, sans `?with=` ; `js/final-polish.js` ne préselectionne plus personne. Le planning ne s'affiche que depuis une page en HTTPS (`frame-ancestors https:` côté Microsoft) : tester avec un serveur HTTPS local, pas en `http://localhost`.
5. Ne pas lancer de serveur local si le système le refuse : ouvrir les fichiers en `file://` avec Playwright.

## Publication
Travailler sur une branche. **La mise en ligne est décidée par les associés.** Après fusion dans `main`, le déploiement GitHub Pages peut demander un déclenchement manuel (`workflow_dispatch` de `deploy-pages.yml`). Aucun outil de mesure d'audience ni de suivi ne s'installe sans validation (consentement, choix de l'outil).

## Accueil : structure des expertises (décembre 2026)
- Les deux sections s'appellent « Nos expertises françaises » (6 vignettes) et « Nos expertises internationales » (deux cartes : société étrangère, pôle franco-américain). La liste « Quel est votre projet ? » n'existe plus. Une brique « Impôt sur le revenu (IRPP) » a été essayée puis retirée à la demande des associés (commit `40474fc` pour la retrouver).
- Toute nouvelle page d'expertise doit être ajoutée aux menus, aux pieds de page (89 pages statiques + `js/site-upgrade.js` + `tools/da/home.body.tpl`), au sitemap (`tools/build_sitemap.py`), à `llms.txt` et aux tables de photos (`tools/add_photos.py`, `js/da-layout.js`).
- Sur les pages anglaises, tous les liens du menu, du pied de page et du corps doivent pointer vers la page jumelle anglaise (jamais vers la page française). Contrôle : aucun lien EN→FR dont la page française a une jumelle EN.
- Le bloc `.seo-crosslinks` est masqué par la feuille de style : ne pas y mettre de contenu à lire (utiliser « Pour aller plus loin »).
- Référencement local : `areaServed` de l'entité AccountingService = France, Paris, Paris 9e, Levallois-Perret, Joinville-le-Pont, Saint-Maur-des-Fossés (aucune adresse ajoutée dans `PostalAddress`). `tools/build_home.py` reprend les blocs JSON-LD et les métadonnées de l'accueil depuis `HEAD:index.html` : modifier ces blocs dans les pages générées, les valider (commit), puis régénérer.
- Identité légale (Kbis du 15/12/2026) : MEYVIN, SAS au capital de 100 €, SIREN 134 110 683, R.C.S. Créteil, EUID FR9401.134110683, siège 2 quai Pierre Brossolette, 94340 Joinville-le-Pont. Publiés : mentions légales, politique de confidentialité, pied de page (ligne R.C.S.), JSON-LD (`legalName`, `identifier` SIREN), `llms.txt`. NE PAS publier : date et lieu de naissance du Président, domicile personnel, objet social détaillé. Le SIRET (NIC), le numéro de TVA intracommunautaire et l'assurance de responsabilité civile professionnelle ne figurent pas sur le Kbis : à fournir par les associés avant de les afficher.
