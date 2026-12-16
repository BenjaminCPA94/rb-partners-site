# Plan de référencement sur 90 jours — Meyvin

Aucun objectif chiffré de trafic ou de position n'est fixé ici : il faut d'abord mesurer l'état de départ avec Google Search Console. Les indicateurs sont listés, les cibles se fixent à J+30.

## Avant de commencer (décisions qui vous reviennent)
1. **Domaine de production.** *(Fait en décembre 2026 : le site est sur https://www.meyvin-experts.com/ ; texte d'origine conservé ci-dessous.)* Le site était sur github.io. Un domaine de marque (par exemple meyvin-experts.com, déjà utilisé pour la messagerie) est l'action la plus structurante. Je ne touche ni au DNS, ni au domaine, ni à la messagerie sans votre accord. Une branche de préparation existe (`test/domaine-meyvin-experts`) et n'est pas fusionnée.
2. **Adresse du cabinet.** L'annuaire de l'Ordre indique Joinville-le-Pont (94) ; le site indique le 9e arrondissement de Paris. Il faut une seule adresse partout (site, annuaire de l'Ordre, fiche Google, annuaires).
3. **Propriété des comptes** : Google Search Console, Bing Webmaster Tools, Google Business Profile.

## Jours 1 à 30 — fondations
| Action | Responsable | Détail |
|---|---|---|
| Valider le domaine et préparer la bascule | Vous, puis moi | Canonicals, hreflang, sitemap, robots.txt, redirections 301 page à page, Search Console « changement d'adresse ». |
| Ouvrir Search Console et Bing Webmaster | Vous | Vérification de propriété ; envoi du sitemap (86 URL). |
| Créer / revendiquer la fiche Google Business Profile | Vous | Catégorie « Expert-comptable », adresse unique, horaires, lien de rendez-vous. |
| Relever l'état de départ | Moi | Lighthouse et PageSpeed sur le site publié ; indexation dans Search Console. |
| Mesure d'audience sobre | Vous (choix), moi | Voir le plan de suivi : outil sans cookie, aucun déploiement sans votre accord. |

## Jours 31 à 60 — contenus
- Approfondir les pages à fort volume dans cet ordre : expert-comptable-paris (3 600), expert-comptable-en-ligne (3 600), expert-comptable-pennylane (1 000), daf-externalise (1 000), tarif-expert-comptable (720), expert-comptable-startup (390), expert-comptable-pme (320), expert-comptable-international (110).
- Publier 8 articles du calendrier (un par semaine), avec sources officielles et liens vers les pages à renforcer.
- Compléter les 7 métadonnées hors plage (voir cartographie).
- Prévoir des emplacements d'exemples tarifaires sur la page des honoraires, à valider par les associés. Aucun prix n'est écrit sans votre accord.

## Jours 61 à 90 — autorité locale et mesure
- **Avis authentiques :** demander un avis Google à chaque client satisfait, sans incitation ni avis rédigé à sa place. Les extraits ne s'affichent sur le site qu'avec l'accord écrit du client.
- **Annuaires professionnels :** annuaire de l'Ordre (adresse à corriger), annuaires de chambres de commerce franco-étrangères et d'associations d'entrepreneurs auxquelles vous appartenez réellement.
- **Partenariats :** échanges de liens éditoriaux avec des acteurs complémentaires (avocats, banques, incubateurs), uniquement s'ils sont réels.
- **Revue à J+90 :** impressions, clics, positions des 8 requêtes cibles, pages indexées, clics de réservation (voir suivi des conversions). Décider ensuite de la suite.

## Référencement dans les assistants IA (ChatGPT, Gemini, Perplexity)
- **Pratiques établies** (déjà en place) : pages lisibles sans JavaScript, données structurées cohérentes (une seule entité AccountingService, Person pour chaque associé), réponses directes dans les FAQ, sources institutionnelles citées, robots.txt qui autorise les robots d'assistants IA.
- **Pratique expérimentale :** `llms.txt` et `llms-full.txt`. À ma connaissance, aucun grand moteur n'a confirmé s'en servir. Coût de maintenance faible (régénéré par script) : je les garde, sans en attendre d'effet mesurable.
- **À faire :** dater et mettre à jour réellement les pages-ressources ; citer BOFiP, Urssaf, service-public.fr ; obtenir des mentions de Meyvin sur des sites tiers fiables.
