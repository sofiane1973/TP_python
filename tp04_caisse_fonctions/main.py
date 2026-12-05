"""TP4 - ma caisse du TP3, cette fois avec des fonctions."""

BOUTIQUE = "ALIMENTATION CHEZ HAMIDOU"
SEUIL_10 = 50000
SEUIL_5 = 20000
TAUX_10 = 0.10
TAUX_5 = 0.05
FRAIS_MOBILE = 0.01


def calculer_taux_remise(montant: int) -> float:
    """Renvoie 0.10, 0.05 ou 0 selon le montant."""
    if montant >= SEUIL_10:
        return TAUX_10
    elif montant >= SEUIL_5:
        return TAUX_5
    else:
        return 0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs."""
    taux = calculer_taux_remise(montant)
    return round(montant * taux)


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais : 1 % en paiement mobile, 0 sinon."""
    if mode == "M":
        return round(net * FRAIS_MOBILE)
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec des espaces pour les milliers, suivi de FCFA."""
    texte = f"{montant:_}".replace("_", " ")
    return texte + " FCFA"


def saisir_entier_positif(message: str) -> int:
    """Redemande le nombre tant qu'il n'est pas plus grand que 0."""
    nombre = int(input(message))
    while nombre <= 0:
        print("Il faut un nombre plus grand que 0 !")
        nombre = int(input(message))
    return nombre


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie E, M ou C."""
    print("Mode de paiement : E = espèces, M = mobile, C = crédit")
    mode = input("Votre choix : ").strip().upper()
    while mode != "E" and mode != "M" and mode != "C":
        print("Choix incorrect !")
        mode = input("Votre choix : ").strip().upper()
    return mode


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne du ticket."""
    montant = quantite * prix_unitaire
    print(f"-> {article:<15}{quantite:>4} x {prix_unitaire:>6} = {montant:>7}")


def afficher_paiement(mode: str) -> None:
    """Affiche le message du mode de paiement."""
    match mode:
        case "E":
            print("Paiement en espèces")
        case "M":
            print("Paiement mobile : 1 % de frais en plus")
        case "C":
            print("Crédit : le montant est noté dans le cahier du client")


def afficher_recapitulatif(
    client: str, nb_articles: int, total: int, remise: int, frais: int
) -> None:
    """Affiche le bas du ticket."""
    net = total - remise + frais
    print("-" * 40)
    print(f"Client            : {client}")
    print(f"Nombre d'articles : {nb_articles}")
    print(f"Montant brut      : {formater_montant(total)}")
    print(f"Remise            : {formater_montant(remise)}")
    if frais > 0:
        print(f"Frais mobile      : {formater_montant(frais)}")
    print(f"NET À PAYER       : {formater_montant(net)}")
    print("=" * 40)


def main() -> None:
    """Programme principal de la caisse."""
    print("=" * 40)
    print(f"{BOUTIQUE:^40}")
    print("=" * 40)
    client = input("Client : ").strip().title()
    print("(nom d'article vide pour terminer)")

    total = 0
    nb_articles = 0
    while True:
        article = input("\nArticle : ").strip().upper()
        if article == "":
            break
        prix = saisir_entier_positif("Prix unitaire : ")
        qte = saisir_entier_positif("Quantité : ")
        afficher_ligne(article, qte, prix)
        total += prix * qte
        nb_articles += 1

    print()
    if nb_articles == 0:
        print("Aucun article, rien à payer.")
        return

    remise = calculer_remise(total)
    mode = saisir_mode_paiement()
    afficher_paiement(mode)
    frais = calculer_frais(total - remise, mode)
    afficher_recapitulatif(client, nb_articles, total, remise, frais)


if __name__ == "__main__":
    main()
