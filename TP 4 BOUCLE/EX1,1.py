N=int(input("N="))
for i in range (1,N+1) :
    S=0
    for M in range(1,int(i//2)+1) :
        if i%M==0 :
            S=+M
    if S==i :
        print(f"le nombre{i}compris entra 1 et {S} est parfait")
