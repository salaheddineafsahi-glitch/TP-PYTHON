appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)

print(" Comparaison :")
print("   appareil_1 == appareil_2 :", appareil_1 == appareil_2)
print("   appareil_1 < appareil_2  :", appareil_1 < appareil_2)
print("   appareil_1 > appareil_2  :", appareil_1 > appareil_2)

toutes_mesures = appareil_1 + appareil_2

print(" Toutes les mesures :", toutes_mesures)

print("   Appareil 1 :", appareil_1)
print("   Appareil 2 :", appareil_2)

moyenne_1 = sum(appareil_1) / len(appareil_1)
moyenne_2 = sum(appareil_2) / len(appareil_2)
print("Moyennes :")

print(f"   Moyenne appareil 1 : {moyenne_1:.2f}")
print(f"   Moyenne appareil 2 : {moyenne_2:.2f}")

print(" Appareil avec la moyenne la plus élevée :")

if moyenne_1 > moyenne_2:
    print("   L'appareil 1 a la moyenne la plus élevée.")
elif moyenne_2 > moyenne_1:
    print("   L'appareil 2 a la moyenne la plus élevée.")
else:
    print("   Les deux appareils ont la même moyenne.")