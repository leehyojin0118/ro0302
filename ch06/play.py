# num = int(input("배수의 합을 구하고자 하는 정수 입력"))


# def dra(na,nb):
#     for nc in range(0,101):
#         sum = 

# sum


# input("100까지", num, "의 배수의 총합:", sum)






num = int(input("배수의 합을 구하고자 하는 정수 입력: "))

def func2(num):
    total = 0
    
    for i in range(1, 101):
        if i % num == 0:
            total = total + i
    return total

print("100까지", num, "의 배수의 총합:", func2(num))
