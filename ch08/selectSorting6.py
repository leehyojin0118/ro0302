ca = [21,10,11,15,13]


def fselsort(ca):

    for nb in range(0,4,1):
        mina = ca[nb]
        minix = nb
        for sb in range(nb+1,5,1): 
            if mina > ca[sb]:    
                mina = ca[sb]     
                minix =sb  

        temp = ca[nb]
        ca[nb]= ca[minix]
        ca[minix] = temp

    return ca,nb



ax = fselsort(ca)



ca = [20,10,11,15,13]
ca1 = [31,40,19,57,17]
ca1= fselsort(ca1)

print(ax)
print(ca1)







