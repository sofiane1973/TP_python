# TP1 - calcul de ma moyenne dans un module
etudiant = "Sofiane"
matiere = "Réseaux et protocoles"
cc = 13
projet = 16.5
examen = 8

moyenne = cc * 0.2 + projet * 0.2 + examen * 0.6

print("Etudiant :", etudiant)
print("Matière :", matiere)
print("CC =", cc, "  Projet =", projet, "  Examen =", examen)
print("Moyenne =", round(moyenne, 2))

if moyenne >= 10:
    print("Bravo, module validé")
else:
    print("Module non validé")
