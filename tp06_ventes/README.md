# TP6 (noté) - Bilan des ventes

Projet créé avec `uv init tp06_ventes`.

Une vente c'est un tuple `(jour, client, article, quantite, prix_unitaire)`, type `Vente`.
Les ventes de l'énoncé sont dans la fonction `creer_ventes`.

- Partie A (dictionnaires) : `chiffre_par_article`, `chiffre_par_client`, `articles_par_client`
- Partie B (ensembles) : `clients_du_jour`, `clients_fideles`
- Partie C (compréhensions) : `grosses_ventes` (liste), `liste_des_articles` (ensemble),
  `prix_des_articles` (dictionnaire), et `meilleur_client` qui utilise `chiffre_par_client`
- Partie D : `main` affiche le bilan

Pour lancer : `uv run main.py`

```
========== BILAN DE LA SEMAINE ==========

Chiffre d'affaires par article :
  riz       10800 FCFA
  huile      6000 FCFA
  sucre      5100 FCFA
  lait       4000 FCFA

Meilleur client : Farida (9000 FCFA)

Articles achetés par client :
  Oumarou  : huile, lait, riz, sucre
  Mariama  : huile, riz, sucre
  Farida   : huile, riz
  Hamza    : lait

Clients venus lundi, mardi et mercredi : Oumarou

Ventes de plus de 3000 FCFA :
  mardi - Farida - 10 riz = 6000 FCFA
  mercredi - Oumarou - 4 sucre = 3400 FCFA

Articles vendus : huile, lait, riz, sucre
Prix unitaires :
  riz         600 FCFA
  sucre       850 FCFA
  huile      1500 FCFA
  lait        500 FCFA
```
