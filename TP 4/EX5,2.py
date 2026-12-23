rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""

print(" Rapport complet :")
print(rapport)

nb_caracteres = len(rapport)
print(" Nombre de caractères :", nb_caracteres)

nb_ecg = rapport.count("ECG")
print(" Nombre d'occurrences de 'ECG' :", nb_ecg)

contient_normal = "Normal" in rapport
print(" Contient le mot 'Normal' :", contient_normal)

nouveau_rapport = rapport.replace("Normal", "À vérifier")
print(" Nouveau rapport :")
print(nouveau_rapport)

lignes = rapport.splitlines()
print(" Lignes séparées (liste) :")
print(lignes)