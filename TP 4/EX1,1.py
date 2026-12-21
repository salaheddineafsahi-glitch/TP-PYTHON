T = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print(" Liste des températures :", T)
print(" Première :", T[0], " Dernière :", T[-1])
print(" Troisième heure :", T[2])
T.append(37.2)
T[1] = 37.0
T.remove(38.2)
print(" Nombre de températures :", len(T))
moyenne = sum(T) / len(T)
print(f" Température moyenne : {moyenne:.2f} °C")
print(" Max :", max(T), " Min :", min(T))
print(" Température > 37.5 °C : ",end=" "  )
for i in T:
    if i > 37.5:
        print(i, end=" ")

