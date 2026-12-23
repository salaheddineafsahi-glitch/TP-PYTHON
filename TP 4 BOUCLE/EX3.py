ch=input("ch:")
RT=""
i=0
while i<len(ch) :
    nb=1
    for d in ch[i+1::] :
          
        if ch [i]!=d :
          break
        nb=nb+1 

    RT=RT+str(nb)+ch[i]
    i+=nb
print (RT)
