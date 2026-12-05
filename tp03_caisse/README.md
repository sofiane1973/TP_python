# TP3 - Caisse avec plusieurs articles

Projet créé avec `uv init tp03_caisse`.

Je reprends mon ticket du TP2 mais avec plusieurs articles. On tape les articles un par
un et on valide un nom vide pour finir. Ensuite le programme calcule la remise (10 % à
partir de 50 000, 5 % à partir de 20 000), demande le mode de paiement (E, M ou C, traité
avec `match`) et affiche le récapitulatif.

Pour lancer : `uv run main.py`

```
========================================
       ALIMENTATION CHEZ HAMIDOU
========================================
Client : ibrahim garba
(nom d'article vide pour terminer)

Article : sac de riz 50kg
Prix unitaire : 24000
Quantité : 2
-> SAC DE RIZ 50KG   2 x  24000 =   48000

Article : spaghetti
Prix unitaire : 400
Quantité : -3
Prix ou quantité incorrect, article ignoré

Article : lait nido
Prix unitaire : 3000
Quantité : 2
-> LAIT NIDO         2 x   3000 =    6000

Article :

Mode de paiement : E = espèces, M = mobile, C = crédit
Votre choix : z
Choix incorrect !
Votre choix : m
Paiement mobile : 1 % de frais en plus
----------------------------------------
Client            : Ibrahim Garba
Nombre d'articles : 2
Montant brut      : 54 000 FCFA
Remise            : 5 400 FCFA
Frais mobile      : 486 FCFA
NET À PAYER       : 49 086 FCFA
========================================
```

## Question 7

J'ai utilisé `while` (un `while True` avec `break` quand le nom est vide), parce qu'on ne
sait pas à l'avance combien d'articles le client va prendre. Le `for` c'est quand on
connaît déjà ce qu'on parcourt.

## Question 8

Si on valide un nom vide dès le début, la boucle s'arrête tout de suite et
`nb_articles` reste à 0. Sans rien faire, le programme demandait quand même le mode
de paiement et affichait un ticket à 0 FCFA, ça n'a pas de sens.

J'ai corrigé avec un `if nb_articles == 0` après la boucle : le programme affiche
« Aucun article, rien à payer. » et s'arrête. Le reste (remise, paiement, ticket) est
dans le `else`.
