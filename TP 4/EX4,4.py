patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}

print(" Informations de tous les patients :")
for code, infos in patients.items():
    print(f"- {code} : {infos}")

print(" Nom du patient P002 :", patients["P002"]["nom"])

print(" Température du patient P003 :", patients["P003"]["temperature"])

patients["P004"] = {"nom": "Salma", "age": 28, "temperature": 36.9}

patients["P001"]["age"] = 26

temperatures = [infos["temperature"] for infos in patients.values()]
moyenne_temp = sum(temperatures) / len(temperatures)
print(f" Température moyenne : {moyenne_temp:.2f} °C")

print(" Patients avec une température > 37.0 °C :")
for code, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(f"- {code} : {infos['nom']} ({infos['temperature']} °C)")

nb_patients = len(patients)
print(f" Nombre total de patients : {nb_patients}")