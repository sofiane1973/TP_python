# TP2 - Ticket de caisse

Projet créé avec `uv init tp02_ticket`.

Le programme demande le client, l'article, le prix et la quantité, puis affiche le
ticket de ma boutique avec la remise de 5 % des clients fidèles.

Pour lancer : `uv run main.py`

```
Nom du client : zeinabou moussa
Article : bidon huile 5l
Prix unitaire : 6500
Quantité : 3

====================================
     ALIMENTATION CHEZ HAMIDOU
====================================
Client : Zeinabou Moussa
------------------------------------
Article        : BIDON HUILE 5L
Prix unitaire  :      6 500 FCFA
Quantité       :          3
Montant brut   :     19 500 FCFA
Remise (5 %)   :        975 FCFA
------------------------------------
NET À PAYER    :     18 525 FCFA
====================================
        Merci et à bientôt !
```

La question 7 (espace pour les milliers) est faite dans le code avec
`f"{montant:_}".replace("_", " ")`.

## Question 5

Si je tape `850,5` pour le prix :

```
ValueError: invalid literal for int() with base 10: '850,5'
```

`input` renvoie le texte `"850,5"` et `int()` n'arrive pas à le transformer en entier
(il y a une virgule et des décimales). Python ne devine pas, il s'arrête avec une
ValueError.

## Question 6

J'ai enlevé le `int()` de la ligne 9 (`qte = input("Quantité : ")`) et j'ai tapé 6.

Le programme plante, mais à la ligne 13 et pas à la ligne 11 :

```
    remise = round(brut * TAUX_FIDELITE)
TypeError: can't multiply sequence by non-int of type 'float'
```

À la ligne 11, `prix * qte` c'est un entier fois le texte `"6"`, et Python accepte :
il répète le texte (850 fois "6"). Donc pas d'erreur. Le problème arrive à la ligne 13
où il faut multiplier ce texte par 0.05, et ça c'est impossible.

Après j'ai remis le `int()`.
