resultat = ("ECG001", "Patient A", 78, "Normal")

id_ecg, nom_patient, frequence, etat = resultat

print("ID :", id_ecg)
print("Patient :", nom_patient)
print("Fréquence :", frequence)
print("État :", etat)

nom_patient, etat = etat, nom_patient
print("Après échange -> nom_patient :", nom_patient, "| etat :", etat)
nom_patient, etat = etat, nom_patient
NT = (id_ecg, frequence, etat)
print(" Nouveau tuple :", NT)
date_mesure = ("21/12/2026",) 
tuple_final = NT + date_mesure
print(" Tuple concaténé :", tuple_final)