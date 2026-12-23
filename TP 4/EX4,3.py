constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}

print("1. Toutes les constantes :")
print(constantes)

print("\n2. Température :", constantes["temperature"])

constantes["frequence_cardiaque"] = 82

constantes["pression_arterielle"] = 120 
print("\n5. Clés et valeurs :")
for cle, valeur in constantes.items():
    print(f"- {cle} : {valeur}")

valeurs_num = [v for v in constantes.values() if isinstance(v, (int, float))]
moyenne = sum(valeurs_num) / len(valeurs_num)
print(f"\n6. Moyenne des valeurs numériques : {moyenne:.2f}")

noms_constantes = list(constantes.keys())
print("\n7. Liste des noms des constantes :")
print(noms_constantes)