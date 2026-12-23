# Création du dictionnaire
equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service"
}

print(" Liste des équipements :")
print(equipements)

print(" État de IRM001 :", equipements["IRM001"])

equipements["DEF001"] = "Fonctionnel"

equipements["ECH001"] = "En maintenance"

del equipements["SCN001"]

print(" Équipements fonctionnels :")
for code, etat in equipements.items():
    if etat == "Fonctionnel":
        print(f"- {code} : {etat}")

nb_total = len(equipements)
print(f" Nombre total d'équipements : {nb_total}")

nb_fonctionnels = list(equipements.values()).count("Fonctionnel")
print(f" Nombre d'équipements fonctionnels : {nb_fonctionnels}")