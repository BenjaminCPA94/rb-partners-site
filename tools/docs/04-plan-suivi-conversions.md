# Plan de suivi des conversions — Meyvin

Rien de ce qui suit n'est déployé. Le suivi suppose un outil de mesure et, selon l'outil, un consentement : c'est une décision qui vous revient.

## Ce qu'il faut distinguer
| Étape | Comment la détecter | Remarque |
|---|---|---|
| Clic vers Bookings (Rachel / Benjamin) | Événement sur les liens `rendez-vous.html?with=…` et sur les liens Bookings directs | Un clic n'est pas un rendez-vous. |
| Rendez-vous réellement réservé | Confirmation Microsoft Bookings (e-mail de réservation) | Seule mesure fiable ; comptage manuel ou via le calendrier. |
| Clic téléphone | Événement sur `tel:` | |
| Contact WhatsApp | Événement sur `wa.me` | |
| Demande par e-mail | Événement sur `mailto:` | |
| Usage d'un simulateur | Événement « résultat affiché » | Mesure l'intérêt, pas la demande. |
| Prospect qualifié | Saisie manuelle après le premier échange | Tableau partagé. |
| Mission signée | Saisie manuelle | Permet de calculer le coût d'acquisition par canal. |

## Mise en place proposée (à valider)
1. **Outil d'audience sans cookie** (par exemple Plausible, Matomo configuré pour être exempté, ou équivalent) : à choisir par vous ; vérifier avec la CNIL ou votre conseil que la configuration retenue dispense bien de consentement.
2. **Événements** : je les ajoute dans un seul fichier JavaScript commun, sans bibliothèque supplémentaire. Aucun envoi de données personnelles.
3. **Paramètres de campagne** (UTM) sur les liens que vous placez dans l'annuaire, la fiche Google et les e-mails, pour savoir d'où vient le clic.
4. **Tableau de suivi** : une feuille avec une ligne par prospect (date, source, associé, qualifié oui/non, mission signée oui/non).

## Ce que je ne fais pas sans votre accord
- Installer un script tiers ou un cookie.
- Brancher Google Analytics, Meta Pixel ou LinkedIn Insight.
- Collecter l'adresse IP ou l'identité des visiteurs.
