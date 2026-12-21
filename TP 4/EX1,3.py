E=["ECG","IRM","Scanner","Echographe","Moniteur multiparametrique"]

print("liste des equip:" ,E)

E.append("Defibrillateur")

E.remove("Scanner")

print("liste des equip:", E)

for i in E :
    if i== "ECG"  :
      print("ECG existe dans la liste. ")

print(" les équipements dont le nom contient plus de 8 caractères:"  ,end="  ,")
for i in E :
    C=len(i)
    if 8<C :
        print( i  , end=" ,")

print()
print("le nombre total d'équipements : " , len(E) )

E1=E.copy()
print("les deux listes : " ,  E , E1)

