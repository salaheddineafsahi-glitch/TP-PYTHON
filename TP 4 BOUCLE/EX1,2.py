N=int(input("N="))
for i in range(1,N+1) :
    s=0
    for m in range (1,int(i//2)+1) :
        if i%m==0 :
            s+=m
    if s==i :
        print(f"le nombre {i} compris entre 1 et {N} est parfait")
        