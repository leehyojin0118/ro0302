b = 0  #초기화
print("b,값", b)

b= 1 #재할당
print("b,값", b)




def scop():
    # global a
    a = 1
    print("함수 내 a 값:", a)


a = 0
print("함수 밖 a", a)

scop()
print("호출 후 aa ", a)