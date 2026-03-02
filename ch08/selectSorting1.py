# ca = [21,10,11,15,13]
# mina = ca[0]
# minix = 0

# for sb in range(1,5,1): #1,2,3,4
#     if mina > ca[sb]:    #21 > 10 = true
#         mina = ca[sb]     #mina = 10
#         minix =sb

# temp = ca[0]
# ca[0]= ca[minix]
# ca[minix] = temp

# print(ca)
    





# # 1차적인 목표 : [10,11,13,15,21]
# # 오름 차순으로
# # 완벽히 이해했습니다


# print("___________")


# mina = ca[1]
# minix = 1

# for sb in range(2,5,1): #1,2,3,4
#     if mina > ca[sb]:    #21 > 10 = true
#         mina = ca[sb]     #mina = 10
#         minix =sb  

# temp = ca[1]
# ca[1]= ca[minix]
# ca[minix] = temp

# print(ca)

# print("___________")

# mina = ca[2]
# minix = 2
# for sb in range(3,5,1): #1,2,3,4
#     if mina > ca[sb]:    #21 > 10 = true
#         mina = ca[sb]    
#         minix =sb  

# temp = ca[2]
# ca[2]= ca[minix]
# ca[minix] = temp

# print(ca)


# print("___________")

# mina = ca[3]
# minix = 3
# for sb in range(4,5,1): 
#     if mina > ca[sb]:    
#         mina = ca[sb]     
#         minix =sb  

# temp = ca[3]
# ca[3]= ca[minix]
# ca[minix] = temp

# print(ca)






ca = [21,10,11,15,13]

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

print(ca)






