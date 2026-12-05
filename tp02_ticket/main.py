# TP2 - ticket de caisse pour un seul article

BOUTIQUE = "ALIMENTATION CHEZ HAMIDOU"
TAUX_FIDELITE = 0.05

client = input("Nom du client : ").strip().title()
article = input("Article : ").strip().upper()
prix = int(input("Prix unitaire : "))
qte = int(input("Quantité : "))

brut = prix * qte
# round() et pas int() : int() coupe les décimales, donc 254.99 donnerait 254
remise = round(brut * TAUX_FIDELITE)
net = brut - remise

prix_txt = f"{prix:_}".replace("_", " ")
brut_txt = f"{brut:_}".replace("_", " ")
remise_txt = f"{remise:_}".replace("_", " ")
net_txt = f"{net:_}".replace("_", " ")

print()
print("=" * 36)
print(f"{BOUTIQUE:^36}")
print("=" * 36)
print(f"Client : {client}")
print("-" * 36)
print(f"{'Article':<14} : {article}")
print(f"{'Prix unitaire':<14} : {prix_txt:>10} FCFA")
print(f"{'Quantité':<14} : {qte:>10}")
print(f"{'Montant brut':<14} : {brut_txt:>10} FCFA")
print(f"{'Remise (5 %)':<14} : {remise_txt:>10} FCFA")
print("-" * 36)
print(f"{'NET À PAYER':<14} : {net_txt:>10} FCFA")
print("=" * 36)
print(f"{'Merci et à bientôt !':^36}")
