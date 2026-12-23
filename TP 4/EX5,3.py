phrase = input("Saisissez une phrase relative au domaine biomédical : ")

print(" En majuscules :", phrase.upper())

print(" En minuscules :", phrase.lower())

nb_caracteres = len(phrase)
print(" Nombre de caractères :", nb_caracteres)

mots = phrase.split()
nb_mots = len(mots)
print(" Nombre de mots :", nb_mots)

voyelles = "aeiouyAEIOUYàâäéèêëîïôöùûüÿÀÂÄÉÈÊËÎÏÔÖÙÛÜŸ"
nb_voyelles = 0
for lettre in phrase:
    if lettre in voyelles:
        nb_voyelles += 1
print(" Nombre de voyelles :", nb_voyelles)

print(" Mots séparés :")
for mot in mots:
    print("-", mot)

if mots:  
    mot_plus_long = max(mots, key=len)
    print(f" Le mot le plus long : {mot_plus_long} ({len(mot_plus_long)} caractères)")
else:
    print(" Aucun mot saisi.")