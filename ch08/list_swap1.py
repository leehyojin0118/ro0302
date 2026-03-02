


ca = [10,11]

print("ca[0]의 값은" , ca[0], end="")
print("ca[0]의 값은", ca[1])

temp = ca[0]
ca[0] = ca[1]
ca[1] = temp
print("ca[0]의 값은", ca[0], end="")
print("ca[0]의 값은", ca[1])



print("++++++++++++++++++++")


def funca(na,nb):
    temp = na
    na=nb
    nb=temp
ca=[10,11]

print("ca[0]의 값은", ca[0], end="")
print("ca[0]의 값은", ca[1])


funca(ca[0],ca[1])

print("ca[0]의 값은", ca[0], end="")
print("ca[0]의 값은", ca[1])

print("++++++++++++++++++++")

ca = [10,11]
cb =ca
print("ca의 값은", ca)
print("cb]의 값은", cb)
temp = cb[0]
cb[0] = cb[1]
cb[1] = temp
print("ca의 값은", ca)
print("cb]의 값은", cb)
print("ca[0]", ca[0], end="")
print("ca[0]", ca[1], end="")
print("ca[0]", cb[0], end="")
print("ca[0]", cb[1], end="")




print("++++++++++++++++++++")
print("++++++++++++++++++++")


def funca(cb):
    temp = cb[0]
    cb[0]=cb[1]
    cb[1]=temp


ca=[10,11]

print("ca[0]의 값은", ca[0], end="")
print("ca[0]의 값은", ca[1])


funca(ca)

print("ca[0]의 값은", ca[0], end="")
print("ca[0]의 값은", ca[1])