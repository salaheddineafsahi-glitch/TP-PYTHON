PA = [36.8, 37.2, 37.0, 36.9]
PB=  [37.1, 38.0, 37.5, 37.3]
C=PA+PB 
print(C)
print("la moyenne des mesures des deux patients:" , sum(C)/len(C))
print("la valeur maximale est :"  ,max(C))
print("la valeur minimale est :"  , min(C))
print("les musures superieures a 37.5:", [i for i in C if i > 37.5] )
X=sorted(C)
print("la nouvelle liste : " , X )