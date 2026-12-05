# TP3 - caisse avec plusieurs articles

BOUTIQUE = "ALIMENTATION CHEZ HAMIDOU"
SEUIL_10 = 50000
SEUIL_5 = 20000
TAUX_10 = 0.10
TAUX_5 = 0.05
FRAIS_MOBILE = 0.01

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
    prix = int(input("Prix unitaire : "))
    qte = int(input("Quantité : "))

    if prix <= 0 or qte <= 0:
        print("Prix ou quantité incorrect, article ignoré")
        continue

    montant = prix * qte
    total += montant
    nb_articles += 1
    print(f"-> {article:<15}{qte:>4} x {prix:>6} = {montant:>7}")

print()
if nb_articles == 0:
    print("Aucun article, rien à payer.")
else:
    if total >= SEUIL_10:
        taux = TAUX_10
    elif total >= SEUIL_5:
        taux = TAUX_5
    else:
        taux = 0
    remise = round(total * taux)
    net = total - remise

    print("Mode de paiement : E = espèces, M = mobile, C = crédit")
    mode = input("Votre choix : ").strip().upper()
    while mode != "E" and mode != "M" and mode != "C":
        print("Choix incorrect !")
        mode = input("Votre choix : ").strip().upper()

    frais = 0
    match mode:
        case "E":
            print("Paiement en espèces")
        case "M":
            frais = round(net * FRAIS_MOBILE)
            print("Paiement mobile : 1 % de frais en plus")
        case "C":
            print("Crédit : le montant est noté dans le cahier du client")
    net = net + frais

    total_txt = f"{total:_}".replace("_", " ")
    remise_txt = f"{remise:_}".replace("_", " ")
    frais_txt = f"{frais:_}".replace("_", " ")
    net_txt = f"{net:_}".replace("_", " ")

    print("-" * 40)
    print(f"Client            : {client}")
    print(f"Nombre d'articles : {nb_articles}")
    print(f"Montant brut      : {total_txt} FCFA")
    print(f"Remise            : {remise_txt} FCFA")
    if frais > 0:
        print(f"Frais mobile      : {frais_txt} FCFA")
    print(f"NET À PAYER       : {net_txt} FCFA")
    print("=" * 40)
