seuil = 20
try:
    note = float(input("Entrez la note de l'etudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)

if note < 0 or note > 20:
    print("Note invalide.")
elif note >= seuil:
    print("Admis")
elif note > 10 or note >= seuil - 2:
    print("Mention bien")
else:
    print("Rattrapage")