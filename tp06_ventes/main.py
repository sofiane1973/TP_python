"""TP6 noté - bilan des ventes de la semaine."""

MONTANT_MIN = 3000

type Vente = tuple[str, str, str, int, int]


def creer_ventes() -> list[Vente]:
    """Renvoie les ventes de la semaine (jour, client, article, quantité, prix)."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]


# Partie A


def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le total vendu (en FCFA) pour chaque article."""
    resultat: dict[str, int] = {}
    for jour, client, article, qte, prix in ventes:
        resultat[article] = resultat.get(article, 0) + qte * prix
    return resultat


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le total dépensé (en FCFA) par chaque client."""
    resultat: dict[str, int] = {}
    for jour, client, article, qte, prix in ventes:
        resultat[client] = resultat.get(client, 0) + qte * prix
    return resultat


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie pour chaque client la liste triée de ses articles, sans doublon."""
    resultat: dict[str, list[str]] = {}
    for jour, client, article, qte, prix in ventes:
        if client not in resultat:
            resultat[client] = []
        if article not in resultat[client]:
            resultat[client].append(article)
    for client in resultat:
        resultat[client].sort()
    return resultat


# Partie B


def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie les clients venus ce jour-là."""
    clients: set[str] = set()
    for jour_vente, client, article, qte, prix in ventes:
        if jour_vente == jour:
            clients.add(client)
    return clients


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie les clients venus tous les jours de la liste."""
    if len(jours) == 0:
        return set()
    fideles = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        fideles = fideles & clients_du_jour(ventes, jour)
    return fideles


# Partie C


def grosses_ventes(ventes: list[Vente]) -> list[Vente]:
    """Renvoie les ventes dont le montant dépasse MONTANT_MIN."""
    return [v for v in ventes if v[3] * v[4] > MONTANT_MIN]


def liste_des_articles(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {v[2] for v in ventes}


def prix_des_articles(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le prix unitaire de chaque article."""
    return {v[2]: v[4] for v in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le client qui a dépensé le plus."""
    depenses = chiffre_par_client(ventes)
    meilleur = ""
    maximum = 0
    for client, montant in depenses.items():
        if montant > maximum:
            maximum = montant
            meilleur = client
    return meilleur


# Partie D


def main() -> None:
    """Affiche le bilan de la semaine."""
    ventes = creer_ventes()

    print("========== BILAN DE LA SEMAINE ==========")

    print("\nChiffre d'affaires par article :")
    chiffres = chiffre_par_article(ventes)
    tri = sorted(chiffres.items(), key=lambda c: c[1], reverse=True)
    for article, total in tri:
        print(f"  {article:<8} {total:>6} FCFA")

    client = meilleur_client(ventes)
    total_client = chiffre_par_client(ventes)[client]
    print(f"\nMeilleur client : {client} ({total_client} FCFA)")

    print("\nArticles achetés par client :")
    for nom, articles in articles_par_client(ventes).items():
        print(f"  {nom:<8} : {', '.join(articles)}")

    fideles = clients_fideles(ventes, ["lundi", "mardi", "mercredi"])
    print("\nClients venus lundi, mardi et mercredi :", ", ".join(sorted(fideles)))

    print(f"\nVentes de plus de {MONTANT_MIN} FCFA :")
    for jour, nom, article, qte, prix in grosses_ventes(ventes):
        print(f"  {jour} - {nom} - {qte} {article} = {qte * prix} FCFA")

    print("\nArticles vendus :", ", ".join(sorted(liste_des_articles(ventes))))
    print("Prix unitaires :")
    for article, prix in prix_des_articles(ventes).items():
        print(f"  {article:<8} {prix:>6} FCFA")


if __name__ == "__main__":
    main()
