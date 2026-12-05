# TP5 - Stock de la boutique

Projet créé avec `uv init tp05_stock`.

Un article c'est un tuple `(nom, prix_unitaire, quantite)` et le stock c'est une liste de
ces tuples. J'ai défini le type `Article` avec :

```python
type Article = tuple[str, int, int]
```

Le menu permet de voir le stock, le voir trié par valeur, voir les articles à commander
(moins de 5), enregistrer une vente et ajouter un article.

Pour lancer : `uv run main.py`

```
N°  Article                 Prix   Qté    Valeur
------------------------------------------------
1   Sac de riz 50 kg       24000     6    144000
2   Bidon d'huile 20 L     21000     2     42000
3   Spaghetti                400    45     18000
4   Lait Nido               3000     3      9000
5   Sucre en morceaux        900    15     13500
6   Bouillon cube             25   200      5000
7   Thé vert                 450    10      4500
------------------------------------------------
Valeur totale : 236000 FCFA
```

## Question 8

On ne peut pas changer la quantité dans le tuple (`stock[i][2] = ...` donne une
TypeError, un tuple ne se modifie pas). Par contre la liste se modifie. Donc dans
`vendre`, je récupère les 3 valeurs du tuple, je crée un nouveau tuple avec la nouvelle
quantité et je le mets à la même place dans la liste :

```python
nom_article, prix, qte = stock[i]
stock[i] = (nom_article, prix, qte - quantite)
```

## Question 10

J'ai utilisé `sorted`. Il renvoie une nouvelle liste triée et le stock reste dans son
ordre. Avec `stock.sort(...)` le stock de la boutique aurait été trié pour de vrai, donc
après le choix 2 les numéros du choix 1 auraient changé. En plus `sort` renvoie `None`,
donc `return stock.sort(...)` aurait renvoyé `None` et l'affichage aurait planté.

## Question 11

Oui, `vendre` modifie la liste reçue : `stock` dans la fonction et `stock` dans `main`
c'est la même liste, donc quand je remplace `stock[i]` ça se voit dans `main`. C'est
voulu, la vente doit baisser le stock.

La docstring le dit : « La liste est modifiée : on remplace le tuple de l'article par un
nouveau tuple. » Elle dit aussi quand la fonction renvoie False.
