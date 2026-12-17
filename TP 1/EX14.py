M_mad = float(input("Entrez le montant en dirhams (MAD) : "))
taux_conversion = float(input("Entrez le taux de conversion (MAD -> EUR) : "))

montant_eur = M_mad * taux_conversion

print("Le montant en euros est :", montant_eur, "EUR")