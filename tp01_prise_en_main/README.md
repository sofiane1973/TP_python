# TP1 - Prise en main

Projet créé avec `uv init tp01_prise_en_main`.

Mon script `main.py` calcule ma moyenne en Réseaux et protocoles avec la règle du cours
(CC 20 %, projet 20 %, examen 60 %) et dit si le module est validé.

Pour lancer : `uv run main.py`

```
Etudiant : Sofiane
Matière : Réseaux et protocoles
CC = 13   Projet = 16.5   Examen = 8
Moyenne = 10.7
Bravo, module validé
```

## Question 2

```
> uv --version
uv 0.13.13 (f213d1e48 2026-12-04 x86_64-pc-windows-msvc)

> uv python list --only-installed
cpython-3.14.6-windows-x86_64-none    C:\Python314\python.exe
cpython-3.14.6-windows-x86_64-none    C:\ProgramData\chocolatey\bin\python3.14.exe
```

Je suis sous Windows et j'avais déjà Python 3.14.6, uv l'a trouvé tout seul.

## Question 4

`2 ** 64` donne `18446744073709551616`.

Ça ne rentre pas dans un unsigned long de 64 bits : le maximum c'est 2^64 - 1 =
18446744073709551615. En C ça déborde (on retombe à 0), en Python non parce que les
entiers n'ont pas de limite.

## Question 5

```
>>> print("As-Salamou Aleykoum !)
SyntaxError: unterminated string literal (detected at line 1)
```

C'est une SyntaxError, la chaîne n'est pas fermée.

## Question 10

- **SyntaxError** : j'ai enlevé les `:` après `if moyenne >= 10`.
  Message : `SyntaxError: expected ':'` à la ligne 15.
- **IndentationError** : j'ai enlevé le retrait du `print` sous le `else`.
  Message : `IndentationError: expected an indented block after 'else' statement on line 17`
  à la ligne 18.
- **NameError** : j'ai écrit `Moyenne` au lieu de `moyenne` dans le `round`.
  Message : `NameError: name 'Moyenne' is not defined. Did you mean: 'moyenne'?` à la ligne 13.

Pour les deux premières rien ne s'affiche, Python refuse de lancer le fichier. Pour la
NameError, les 3 premiers print s'affichent et ça plante seulement à la ligne 13.
