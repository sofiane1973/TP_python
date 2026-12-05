# TP4 - Caisse avec des fonctions

J'ai copié mon projet `tp03_caisse` (sans le `.venv`) et j'ai réorganisé le code en
fonctions. À part les constantes, il n'y a plus de variables en dehors des fonctions,
tout est dans `main()`.

Mes fonctions :

- calcul : `calculer_taux_remise`, `calculer_remise`, `calculer_frais`, `formater_montant`
  (pas de `input` ni de `print` dedans)
- saisie : `saisir_entier_positif`, `saisir_mode_paiement`
- affichage : `afficher_ligne`, `afficher_paiement`, `afficher_recapitulatif`
- `main` qui appelle tout ça

Pour lancer : `uv run main.py`

L'affichage est le même qu'au TP3 (j'ai testé avec les mêmes saisies). La seule
différence : avec `saisir_entier_positif`, si on tape un prix ou une quantité à 0 ou
négatif, le programme redemande au lieu d'ignorer l'article.

## Question 11

```
> uv run python
>>> from main import calculer_remise
>>> calculer_remise(12000)
0
>>> calculer_remise(35000)
1750
>>> calculer_remise(80000)
8000
```

C'est bien ce qu'il faut : 12 000 est en dessous de 20 000 donc pas de remise, 35 000
est entre les deux seuils donc 5 % (1 750), et 80 000 est au-dessus de 50 000 donc 10 %
(8 000).

Avec le TP3 ce n'était pas possible : il n'y avait pas de fonction `calculer_remise`, le
calcul était au milieu du script avec les `input`. Et si on importait le fichier, tout le
programme se lançait. Maintenant le programme est dans `main()` et il ne démarre qu'avec
`if __name__ == "__main__":`, donc l'import ne lance rien.
