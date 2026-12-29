# Tests manuels

Chaque scénario a été lancé depuis le menu (`python main.py`).

| N° | Scénario | Action | Résultat attendu | Résultat |
|---|---|---|---|---|
| 1 | Connexion à la base | Lancer `python main.py` | Le menu s'affiche sans erreur | OK |
| 2 | Liste des livres | Option 1 | Tous les livres s'affichent | OK |
| 3 | Liste des adhérents | Option 2 | Tous les adhérents s'affichent | OK |
| 4 | Recherche par titre | Option 3, `pokou` | « Reine Pokou » apparaît | OK |
| 5 | Recherche par auteur | Option 3, `kourouma` | « Les Soleils des independances » apparaît | OK |
| 6 | Recherche par catégorie | Option 3, `roman` | Plusieurs livres apparaissent | OK |
| 7 | Recherche sans résultat | Option 3, `zzz` | « Aucun livre trouve. » | A tester |
| 8 | Ajout d'un adhérent | Option 4 | « Adherent ajoute avec succes ! » | OK |
| 9 | Ajout d'un adhérent avec email déjà utilisé | Option 4, même email | Message d'erreur, pas de plantage | A tester |
| 10 | Ajout d'un livre | Option 5 | « Livre ajoute avec succes ! » | OK |
| 11 | Ajout d'un livre avec un nouvel auteur | Option 5, réponse `n` | L'auteur est créé, puis le livre est ajouté | A tester |
| 12 | Ajout d'un exemplaire | Option 6 | « Exemplaire ajoute avec succes ! » | OK |
| 13 | Emprunt normal | Option 7, exemplaire disponible | « Emprunt enregistre ! » avec la date de retour | OK |
| 14 | Emprunt refusé : limite atteinte | Option 7, adhérent Étudiant ayant déjà 2 emprunts | « Refuse : ... maximum : 2 » | OK |
| 15 | Emprunt refusé : exemplaire déjà emprunté | Option 7, exemplaire « EMPRUNTE » | « Refuse : cet exemplaire est deja emprunte. » | OK |
| 16 | Retour en retard | Option 8, emprunt en retard | Jours de retard et pénalité (jours x 100) | OK |
| 17 | Retour sans retard | Option 7 puis option 8 | « Aucun retard, pas de penalite. » | A tester |
| 18 | Retour déjà fait | Option 8, emprunt déjà rendu | « Refuse : cet emprunt a deja ete rendu. » | A tester |
| 19 | Réservation d'un livre indisponible | Option 10 | « Reservation enregistree » | OK |
| 20 | Réservation d'un livre disponible | Option 10 | « Refuse : ... est disponible » | A tester |
| 21 | Tableau de bord | Option 11 | Livres les plus empruntés, adhérents en retard, total des pénalités | OK |
| 22 | Export CSV | Option 12 | Fichier `statistiques.csv` créé et lisible dans Excel | OK |

## Remarques

- Pénalité : 100 par jour de retard (`TARIF_PAR_JOUR` dans `emprunts.py`).
- Les limites d'emprunts viennent de la table `abonnement` (Étudiant : 2, Standard : 3, Premium : 5).