"""TP5 - gestion du stock de la boutique avec une liste de tuples."""

SEUIL = 5

type Article = tuple[str, int, int]


def creer_stock_initial() -> list[Article]:
    """Renvoie le stock du début (nom, prix unitaire, quantité)."""
    return [
        ("Sac de riz 50 kg", 24000, 6),
        ("Bidon d'huile 20 L", 21000, 2),
        ("Spaghetti", 400, 45),
        ("Lait Nido", 3000, 3),
        ("Sucre en morceaux", 900, 15),
        ("Bouillon cube", 25, 200),
        ("Thé vert", 450, 10),
    ]


def valeur_totale(stock: list[Article]) -> int:
    """Renvoie la valeur de tout le stock."""
    total = 0
    for nom, prix, qte in stock:
        total += prix * qte
    return total


def articles_a_commander(stock: list[Article], seuil: int) -> list[str]:
    """Renvoie les noms des articles dont la quantité est plus petite que le seuil."""
    a_commander: list[str] = []
    for nom, prix, qte in stock:
        if qte < seuil:
            a_commander.append(nom)
    return a_commander


def trier_par_valeur(stock: list[Article]) -> list[Article]:
    """Renvoie une nouvelle liste triée par valeur (la plus grande d'abord)."""
    return sorted(stock, key=lambda article: article[1] * article[2], reverse=True)


def chercher(stock: list[Article], nom: str) -> int | None:
    """Renvoie la position de l'article, sans regarder les majuscules, ou None."""
    for i, article in enumerate(stock):
        if article[0].lower() == nom.lower():
            return i
    return None


def ajouter_article(stock: list[Article], article: Article) -> None:
    """Ajoute l'article au stock s'il n'y est pas déjà (la liste est modifiée)."""
    if chercher(stock, article[0]) is None:
        stock.append(article)


def vendre(stock: list[Article], nom: str, quantite: int) -> bool:
    """Enlève la quantité vendue du stock et renvoie True.

    La liste est modifiée : on remplace le tuple de l'article par un nouveau tuple.
    Renvoie False si l'article n'existe pas ou s'il n'y en a pas assez.
    """
    i = chercher(stock, nom)
    if i is None:
        return False
    nom_article, prix, qte = stock[i]
    if quantite <= 0 or quantite > qte:
        return False
    stock[i] = (nom_article, prix, qte - quantite)
    return True


def afficher_stock(stock: list[Article]) -> None:
    """Affiche le stock sous forme de tableau."""
    print(f"{'N°':<4}{'Article':<20}{'Prix':>8}{'Qté':>6}{'Valeur':>10}")
    print("-" * 48)
    for i, (nom, prix, qte) in enumerate(stock, start=1):
        print(f"{i:<4}{nom:<20}{prix:>8}{qte:>6}{prix * qte:>10}")
    print("-" * 48)
    print(f"Valeur totale : {valeur_totale(stock)} FCFA")


def main() -> None:
    """Menu de gestion du stock."""
    stock = creer_stock_initial()

    while True:
        print()
        print("===== STOCK CHEZ HAMIDOU =====")
        print("1. Voir le stock")
        print("2. Voir le stock trié par valeur")
        print("3. Articles à commander")
        print("4. Enregistrer une vente")
        print("5. Ajouter un article")
        print("0. Quitter")
        choix = input("Choix : ").strip()

        match choix:
            case "1":
                afficher_stock(stock)
            case "2":
                afficher_stock(trier_par_valeur(stock))
            case "3":
                liste = articles_a_commander(stock, SEUIL)
                if len(liste) == 0:
                    print("Rien à commander")
                else:
                    print("A commander :", ", ".join(liste))
            case "4":
                nom = input("Article vendu : ").strip()
                qte = int(input("Quantité : "))
                if vendre(stock, nom, qte):
                    print("Vente enregistrée")
                else:
                    print("Impossible : article inconnu ou stock insuffisant")
            case "5":
                nom = input("Nom de l'article : ").strip()
                if nom == "" or chercher(stock, nom) is not None:
                    print("Nom vide ou article déjà dans le stock")
                else:
                    prix = int(input("Prix unitaire : "))
                    qte = int(input("Quantité : "))
                    ajouter_article(stock, (nom, prix, qte))
                    print("Article ajouté")
            case "0":
                print("Au revoir !")
                break
            case _:
                print("Choix invalide")


if __name__ == "__main__":
    main()
