F = [72, 75, 80, 78, 85, 90, 76, 82]
print("les frequence:" , F)
F.append(85)
print("apres ajoute une frequence:" , F)
F.sort()
print("Ordre croissant :", F)
F.sort(reverse=True)
print("Orde decoissant :" , F)

print("le nombre de mesures egales a 80 = " , F.count(80))

print(" La frequence 90 est-elle presente ? :", 90 in F)

print(" nouvelle liste contenant uniquementles frequences superieures a 80:" , [i for i in F if i > 80])

print("le moyenne des freqence",sum(F)/len(F))