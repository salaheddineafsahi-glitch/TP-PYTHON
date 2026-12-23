identifiant = " p001-2026 "

print(" Chaîne initiale :", repr(identifiant))

identifiant = identifiant.strip()

identifiant = identifiant.upper()

identifiant = identifiant.replace("-", "_")

commence_par_p001 = identifiant.startswith("P001")
print(" Commence par 'P001' :", commence_par_p001)

contient_2026 = "2026" in identifiant
print(" Contient '2026' :", contient_2026)

print(" Résultat final :", identifiant)