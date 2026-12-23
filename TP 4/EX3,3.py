groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}

communes = groupe_A.intersection(groupe_B)
print(" Compétences communes :", communes)

propres_A = groupe_A.difference(groupe_B)
print(" Compétences propres au groupe A :", propres_A)

propres_B = groupe_B.difference(groupe_A)
print(" Compétences propres au groupe B :", propres_B)

toutes = groupe_A.union(groupe_B)
print(" Toutes les compétences disponibles :", toutes)

possede_tout = groupe_A.issuperset(groupe_B)
print(" Le groupe A possède toutes les compétences du groupe B ? :", possede_tout)


